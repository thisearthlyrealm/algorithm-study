#include <iostream>
#include <vector>
#include <algorithm>
#include <tuple>
#include <functional>
#include <queue>
using namespace std;
class Edge {
public:
    int v;
    int w;
    int c;
    Edge(int v,int w,int c) {
        this->v=v;
        this->w=w;
        this->c=c;
    }
};
int solution(vector<vector<Edge>>& graph,int n) {
    priority_queue<tuple<int,int,int>,vector<tuple<int,int,int>>,greater<>> pq;
    vector<vector<int>> dist(n+1,vector<int>(8,-1));
    pq.emplace(0,1,0);
    dist[1][0]=0;
    while(!pq.empty()) {
        auto[d,u,mask]=pq.top();
        pq.pop();
        if (d!=dist[u][mask]) {
            continue;
        }
        for (auto& e:graph[u]) {
            int new_mask=mask|e.c;
            int new_dist=d+e.w;
            if (dist[e.v][new_mask]==-1|| new_dist<dist[e.v][new_mask]) {
                dist[e.v][new_mask]=new_dist;
                pq.emplace(dist[e.v][new_mask],e.v,new_mask);
            }
        }
    }
    if (dist[n][7]==-1) {
        return -1;
    }
    return dist[n][7];
}
int main() {
    int n,m;
    cin>>n>>m;
    vector<vector<Edge>> graph(n+1);
    for(int i=0;i<m;i++) {
        int u,v,w;
        char c;
        cin>>u>>v>>w>>c;
        int color;
        if (c=='R') {color=1;
        }else if (c=='G') {color=2;
        }else {color=4;}
        graph[u].emplace_back(v,w,color);
        graph[v].emplace_back(u,w,color);
    }
    int ans=solution(graph,n);
    cout<<ans<<endl;
    return 0;
}