//
#include <iostream>
#include <vector>
#include <algorithm>
#include <queue>
#include <climits>
#include <tuple>
#include <functional>
typedef long long ll;
using namespace std;
ll solution(vector<vector<pair<int,ll>>>& graph,int n,int m) {
    vector<vector<ll>> dist(n+1,vector<ll>(2,INT_MAX));
    priority_queue<tuple<ll,int,int>,vector<tuple<ll,int,int>>,greater<tuple<ll,int,int>>> pq;
    pq.emplace(0,1,0);
    dist[1][0]=0;
    while(!pq.empty()) {
        auto [d,u,used]=pq.top();
        pq.pop();
        if (d!=dist[u][used]) continue;
        for (auto [v,w] : graph[u]) {
            if (used) {
                if (dist[v][1]>dist[u][1]+w) {
                    dist[v][1]=dist[u][1]+w;
                    pq.emplace(dist[v][1],v,1);
                }
            }else {
                if (dist[v][0]>dist[u][0]+w) {
                    dist[v][0]=dist[u][0]+w;
                    pq.emplace(dist[v][0],v,0);
                }
                if (dist[v][1]>dist[u][0]) {
                    dist[v][1]=dist[u][0];
                    pq.emplace(dist[v][1],v,1);
                }
            }
        }
    }
    return min(dist[n][0],dist[n][1]);
}
int main() {
    int n,m;
    cin>>n>>m;
    vector<vector<pair<int,ll>>> graph(n+1);
    int u,v;
    ll w;
    for (int i=0;i<m;i++) {
        cin>>u>>v>>w;
        graph[u].emplace_back(v,w);
        graph[v].emplace_back(u,w);
    }
    ll ans=solution(graph,n,m);
    cout<<ans<<endl;
    return 0;
}