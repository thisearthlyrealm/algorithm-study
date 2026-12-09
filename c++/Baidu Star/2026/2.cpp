#include <algorithm>
#include <iostream>
#include <vector>
#include <set>
#include <climits>
using namespace std;

// big：最大的 m+1 个连续段长度
// small：剩余连续段长度
multiset<int> big,small;

long long sum_big=0;
int limit;


// 1. 加入一个新的连续段长度
void add_len(int x) {
    if ((int)big.size()<limit) {
        big.insert(x);
        sum_big+=x;
        return;
    }

    if (x>*big.begin()) {
        int y=*big.begin();

        big.erase(big.begin());
        sum_big-=y;

        small.insert(y);

        big.insert(x);
        sum_big+=x;
    }else {
        small.insert(x);
    }
}


// 2. 删除一个连续段长度
void erase_len(int x) {
    auto it=big.find(x);

    if (it!=big.end()) {
        big.erase(it);
        sum_big-=x;

        if ((int)big.size()<limit && !small.empty()) {
            auto jt=prev(small.end());
            int y=*jt;

            small.erase(jt);

            big.insert(y);
            sum_big+=y;
        }
    }else {
        it=small.find(x);

        if (it!=small.end()) {
            small.erase(it);
        }
    }
}


// 3. 原数组 pos：0 -> 1
void add(int pos,set<pair<int,int>>& seg) {
    int L=pos,R=pos;

    // 找右边候选区间
    auto it1=seg.lower_bound({pos+1,-1});

    bool has_right=false;
    if (it1!=seg.end() && it1->first==pos+1) {
        has_right=true;
        R=it1->second;
    }

    // 找左边候选区间
    bool has_left=false;
    if (it1!=seg.begin()) {
        auto it2=prev(it1);

        if (it2->second==pos-1) {
            has_left=true;
            L=it2->first;
        }
    }

    // 删除原左段
    if (has_left) {
        auto it2=prev(it1);

        int len=it2->second-it2->first+1;
        erase_len(len);

        seg.erase(it2);
    }

    // 删除原右段
    if (has_right) {
        int len=it1->second-it1->first+1;
        erase_len(len);

        seg.erase(it1);
    }

    // 加入新的合并段
    seg.insert({L,R});
    add_len(R-L+1);
}


// 4. 原数组 pos：1 -> 0
void remove_pos(int pos,set<pair<int,int>>& seg) {
    // 找左端点 <= pos 的最后一个区间
    auto it=seg.upper_bound({pos,INT_MAX});

    if (it==seg.begin()) {
        return;
    }

    it=prev(it);

    // 没有包含 pos
    if (it->second<pos) {
        return;
    }

    int L=it->first;
    int R=it->second;

    // 删除旧连续段长度
    erase_len(R-L+1);

    // 删除旧连续段
    seg.erase(it);

    // 左边剩余部分
    if (L<pos) {
        seg.insert({L,pos-1});
        add_len(pos-L);
    }

    // 右边剩余部分
    if (pos<R) {
        seg.insert({pos+1,R});
        add_len(R-pos);
    }
}


// 5. 双指针
long long solution(int n,int m,int k,vector<int>& a) {
    vector<pair<int,int>> b;

    for (int i=0;i<n;i++) {
        b.emplace_back(a[i],i);
    }

    sort(b.begin(),b.end());

    // 初始化
    big.clear();
    small.clear();
    sum_big=0;
    limit=m+1;

    set<pair<int,int>> seg;

    int l=0;
    long long ans=LLONG_MAX;

    for (int r=0;r<n;r++) {
        // b[r] 加入当前值域
        int pos=b[r].second;
        add(pos,seg);

        // 最大 m+1 个连续段总长度 >= k
        // 当前值域可行，尝试缩小左端点
        while (sum_big>=k) {
            ans=min(ans,(long long)b[r].first-b[l].first);

            remove_pos(b[l].second,seg);
            l++;
        }
    }

    return ans;
}


int main() {
    int n,m,k;
    cin>>n>>m>>k;

    vector<int> a(n);

    for (int i=0;i<n;i++) {
        cin>>a[i];
    }

    cout<<solution(n,m,k,a)<<endl;

    return 0;
}