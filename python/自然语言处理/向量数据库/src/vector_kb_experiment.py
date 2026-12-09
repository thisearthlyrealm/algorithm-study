# -*- coding: utf-8 -*-
"""
上机任务二：基于向量数据库的企业级知识库构建实战
功能：数据采集与清洗、智能切片、Embedding向量化、FAISS/NumPy向量入库、相似性检索、结果可视化。
说明：优先使用 sentence-transformers 的 BAAI/bge-small-zh-v1.5；若本地未安装或无模型，则自动回退到 TF-IDF+SVD 向量化，保证代码可运行。
"""

import csv
import html.parser
import json
import math
import os
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

import matplotlib.pyplot as plt
import matplotlib.font_manager as font_manager

# Windows 中文字体配置 — 自动查找系统可用中文字体
_ZH_FONT_NAMES = ['Microsoft YaHei', 'SimHei', 'SimSun', 'DengXian', 'KaiTi', 'FangSong']
_avail_fonts = [f.name for f in font_manager.fontManager.ttflist]
_zh_avail = [name for name in _ZH_FONT_NAMES if name in _avail_fonts]
if _zh_avail:
    plt.rcParams['font.sans-serif'] = _zh_avail + plt.rcParams.get('font.sans-serif', [])
else:
    # 模糊匹配：查找名称中含有中文字体关键词的字体
    _fallback = [f.name for f in font_manager.fontManager.ttflist
                 if any(kw in f.name.lower() for kw in ['yahei', 'simhei', 'simsun', 'dengxian', 'noto sans cjk'])]
    if _fallback:
        plt.rcParams['font.sans-serif'] = _fallback + plt.rcParams.get('font.sans-serif', [])
plt.rcParams['axes.unicode_minus'] = False
import networkx as nx
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity, euclidean_distances
from sklearn.decomposition import TruncatedSVD

BASE_DIR=Path(__file__).resolve().parents[1]
DATA_DIR=BASE_DIR/'data'
RESULT_DIR=BASE_DIR/'results'
RESULT_DIR.mkdir(exist_ok=True)

@dataclass
class Document:
    source:str
    title:str
    text:str

@dataclass
class Chunk:
    text:str
    metadata:Dict[str, object]

class SimpleHTMLTextExtractor(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts=[]
        self.current_title='网页内容'
    def handle_starttag(self, tag, attrs):
        if tag in {'h1','h2','h3','p','br'}:
            self.parts.append('\n')
    def handle_data(self, data):
        text=data.strip()
        if text:
            self.parts.append(text)
    def get_text(self):
        return '\n'.join([p.strip() for p in self.parts if p.strip()])

def clean_text(text:str)->str:
    """文本清洗：统一编码语义、去除乱码/特殊字符/空行/重复空白。"""
    text=unicodedata.normalize('NFKC', text)
    text=text.encode('utf-8', errors='ignore').decode('utf-8', errors='ignore')
    text=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', text)
    text=re.sub(r'[★◆●▲■□◇※]+', '', text)
    lines=[]
    seen=set()
    for line in text.splitlines():
        line=re.sub(r'\s+', ' ', line).strip()
        if not line or len(line)<4:
            continue
        if line in seen:
            continue
        seen.add(line)
        lines.append(line)
    return '\n'.join(lines)

def load_markdown(path:Path)->List[Document]:
    raw=path.read_text(encoding='utf-8')
    text=clean_text(raw)
    docs=[]
    current_title='未命名章节'
    current=[]
    for line in text.splitlines():
        if line.startswith('#'):
            if current:
                docs.append(Document(path.name,current_title,'\n'.join(current)))
                current=[]
            current_title=line.strip('# ').strip()
        else:
            current.append(line)
    if current:
        docs.append(Document(path.name,current_title,'\n'.join(current)))
    return docs

def load_csv(path:Path)->List[Document]:
    docs=[]
    with path.open('r',encoding='utf-8') as f:
        for row in csv.DictReader(f):
            title=f"{row['source']}-{row['category']}"
            docs.append(Document(path.name,title,clean_text(row['text'])))
    return docs

def load_html(path:Path)->List[Document]:
    parser=SimpleHTMLTextExtractor()
    parser.feed(path.read_text(encoding='utf-8'))
    text=clean_text(parser.get_text())
    docs=[]
    current='网页内容'
    buf=[]
    for line in text.splitlines():
        if line.endswith('说明') or line.startswith('向量数据库'):
            if buf:
                docs.append(Document(path.name,current,'\n'.join(buf)))
            current=line
            buf=[]
        else:
            buf.append(line)
    if buf:
        docs.append(Document(path.name,current,'\n'.join(buf)))
    return docs

def load_documents()->List[Document]:
    docs=[]
    docs.extend(load_markdown(DATA_DIR/'company_profile.md'))
    docs.extend(load_csv(DATA_DIR/'supply_chain.csv'))
    docs.extend(load_html(DATA_DIR/'tech_notes.html'))
    return docs

def smart_chunk_documents(docs:List[Document], max_chars:int=120, overlap:int=25)->List[Chunk]:
    """智能切片：优先按段落/句号切分；过长片段使用固定长度滑动窗口。"""
    chunks=[]
    for doc in docs:
        sentences=re.split(r'(?<=[。！？.!?])', doc.text)
        buffer=''
        idx=0
        for sent in sentences:
            sent=sent.strip()
            if not sent:
                continue
            if len(buffer)+len(sent)<=max_chars:
                buffer+=sent
            else:
                if buffer:
                    chunks.append(Chunk(buffer, {'source':doc.source,'section':doc.title,'chunk_id':idx,'strategy':'paragraph_sentence'}))
                    idx+=1
                if len(sent)>max_chars:
                    start=0
                    while start<len(sent):
                        part=sent[start:start+max_chars]
                        chunks.append(Chunk(part, {'source':doc.source,'section':doc.title,'chunk_id':idx,'strategy':'sliding_window'}))
                        idx+=1
                        start+=max_chars-overlap
                    buffer=''
                else:
                    buffer=sent
        if buffer:
            chunks.append(Chunk(buffer, {'source':doc.source,'section':doc.title,'chunk_id':idx,'strategy':'paragraph_sentence'}))
    return chunks

class EmbeddingModel:
    """Embedding封装：优先真实语义模型，失败后使用本地TF-IDF+SVD保证实验可复现。"""
    def __init__(self):
        self.model_type='tfidf_svd_local_fallback'
        self.model=None
        self.vectorizer=None
        self.svd=None
        # 尝试加载语义模型；若网络不通则快速降级到本地 TF-IDF+SVD
        try:
            import socket, warnings
            from sentence_transformers import SentenceTransformer
            old_timeout = socket.getdefaulttimeout()
            socket.setdefaulttimeout(8)
            try:
                self.model = SentenceTransformer('BAAI/bge-small-zh-v1.5')
                self.model_type = 'BAAI/bge-small-zh-v1.5'
            except Exception:
                warnings.warn('HuggingFace 模型加载失败，降级到本地 TF-IDF+SVD 向量化')
            finally:
                socket.setdefaulttimeout(old_timeout)
        except Exception:
            self.model = None
    def fit_transform(self, texts:List[str])->np.ndarray:
        if self.model is not None:
            vectors=self.model.encode(texts, normalize_embeddings=True)
            return np.asarray(vectors, dtype='float32')
        self.vectorizer=TfidfVectorizer(analyzer='char', ngram_range=(2,4), min_df=1)
        tfidf=self.vectorizer.fit_transform(texts)
        n_components=min(64, max(2, min(tfidf.shape)-1))
        self.svd=TruncatedSVD(n_components=n_components, random_state=42)
        vectors=self.svd.fit_transform(tfidf)
        return vectors.astype('float32')
    def transform(self, texts:List[str])->np.ndarray:
        if self.model is not None:
            return np.asarray(self.model.encode(texts, normalize_embeddings=True), dtype='float32')
        tfidf=self.vectorizer.transform(texts)
        return self.svd.transform(tfidf).astype('float32')

class VectorIndex:
    """向量数据库层：优先FAISS；若无FAISS，使用NumPy矩阵模拟向量索引。"""
    def __init__(self, vectors:np.ndarray, chunks:List[Chunk]):
        self.vectors=vectors.astype('float32')
        self.chunks=chunks
        self.backend='numpy_matrix_index'
        self.faiss_index_l2=None
        try:
            import faiss
            self.backend='FAISS_IndexFlatL2'
            self.faiss=faiss
            self.faiss_index_l2=faiss.IndexFlatL2(self.vectors.shape[1])
            self.faiss_index_l2.add(self.vectors)
        except Exception:
            self.faiss=None
    def search_cosine(self, query_vec:np.ndarray, top_k:int=3)->List[Dict]:
        sims=cosine_similarity(query_vec.reshape(1,-1), self.vectors)[0]
        order=np.argsort(-sims)[:top_k]
        return [self._pack(i, float(sims[i]), 'cosine') for i in order]
    def search_l2(self, query_vec:np.ndarray, top_k:int=3)->List[Dict]:
        if self.faiss_index_l2 is not None:
            dists, ids=self.faiss_index_l2.search(query_vec.reshape(1,-1).astype('float32'), top_k)
            return [self._pack(int(i), float(d), 'euclidean') for i,d in zip(ids[0], dists[0])]
        dists=euclidean_distances(query_vec.reshape(1,-1), self.vectors)[0]
        order=np.argsort(dists)[:top_k]
        return [self._pack(i, float(dists[i]), 'euclidean') for i in order]
    def _pack(self, i:int, score:float, metric:str)->Dict:
        return {'metric':metric,'score':round(score,4),'text':self.chunks[i].text,'metadata':self.chunks[i].metadata}

def extract_entities_relations(chunks:List[Chunk])->Tuple[List[Dict], List[Dict]]:
    entity_terms=['订单系统','仓储部门','质量追溯模块','供应链金融','物流模块','客户咨询','Embedding 模型','FAISS','Chroma','Milvus','Qdrant','企业级知识库','向量数据库','元数据','汽车零部件','华中智造科技有限公司']
    relations=[]
    entities=[]
    all_text='\n'.join(c.text for c in chunks)
    for term in entity_terms:
        if term in all_text:
            entities.append({'entity':term,'type':'业务/技术实体'})
    patterns=[('订单系统','记录','客户名称/车型/零部件编码'),('仓储部门','关注','库存数量/库位编码'),('质量追溯模块','关联','供应商/生产批次/质检结果'),('供应链金融','评估','融资风险'),('Embedding 模型','转换','高维向量'),('FAISS','支持','本地向量检索'),('企业级知识库','保留','来源与切片元数据')]
    for s,p,o in patterns:
        if s in all_text:
            relations.append({'subject':s,'predicate':p,'object':o})
    return entities,relations

def save_wordcloud_like(chunks:List[Chunk]):
    text=''.join(c.text for c in chunks)
    words=re.findall(r'[\u4e00-\u9fa5]{2,}|[A-Za-z]{2,}', text)
    stop={'需要','可以','通过','文本','企业','模块','结果','用于','包括','关注','来源'}
    cnt=Counter(w for w in words if w not in stop)
    common=cnt.most_common(20)
    plt.figure(figsize=(10,6))
    plt.bar([w for w,_ in common],[v for _,v in common])
    plt.xticks(rotation=45, ha='right')
    plt.title('关键词词频图（替代词云图，基于清洗后语料）')
    plt.tight_layout()
    plt.savefig(RESULT_DIR/'wordcloud_keywords.png', dpi=180)
    plt.close()

def save_kg(relations:List[Dict]):
    g=nx.DiGraph()
    for r in relations:
        g.add_edge(r['subject'], r['object'], label=r['predicate'])
    plt.figure(figsize=(10,7))
    pos=nx.spring_layout(g, seed=42, k=0.8)
    nx.draw(g, pos, with_labels=True, node_size=2000, font_size=9, arrows=True)
    edge_labels=nx.get_edge_attributes(g,'label')
    nx.draw_networkx_edge_labels(g, pos, edge_labels=edge_labels, font_size=8)
    plt.title('企业知识图谱可视化效果图')
    plt.tight_layout()
    plt.savefig(RESULT_DIR/'knowledge_graph.png', dpi=180)
    plt.close()

def main():
    docs=load_documents()
    chunks=smart_chunk_documents(docs)
    model=EmbeddingModel()
    vectors=model.fit_transform([c.text for c in chunks])
    index=VectorIndex(vectors, chunks)
    questions=['如何查询汽车零部件库存和订单状态？','Embedding模型和向量数据库有什么作用？','供应链金融如何评估融资风险？']
    search_results=[]
    for q in questions:
        qv=model.transform([q])[0]
        search_results.append({'question':q,'top_k':index.search_cosine(qv, top_k=3)})
    compare_q='文本切片会怎样影响向量检索效果？'
    qv=model.transform([compare_q])[0]
    metric_compare={'question':compare_q,'cosine':index.search_cosine(qv,3),'euclidean':index.search_l2(qv,3)}
    entities,relations=extract_entities_relations(chunks)
    save_wordcloud_like(chunks)
    save_kg(relations)
    output={
        'document_count':len(docs),
        'chunk_count':len(chunks),
        'embedding_model':model.model_type,
        'vector_dimension':int(vectors.shape[1]),
        'vector_db_backend':index.backend,
        'search_results':search_results,
        'metric_compare':metric_compare,
        'entities':entities,
        'relations':relations
    }
    (RESULT_DIR/'experiment_results.json').write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding='utf-8')
    with (RESULT_DIR/'entity_relation_triples.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f, fieldnames=['subject','predicate','object'])
        writer.writeheader(); writer.writerows(relations)
    print(json.dumps(output, ensure_ascii=False, indent=2))

if __name__=='__main__':
    main()
