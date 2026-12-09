#include <iostream>
#include <vector>
#include <climits>
#include <queue>
using namespace std;
typedef long long ll;
ll solution(vector<vector<pair<int,ll>>>& graph,int n,int m) {
    vector<ll> dist(n+1,INT_MAX);
    vector<int> used(n+1,0);
    priority_queue<pair<ll,int>,vector<pair<ll,int>>,greater<>> pq;
    dist[1]=0;
    ll ans=0;
    int cnt=0;
    pq.emplace(0,1);
    while (!pq.empty()) {
        auto [d,u]=pq.top();
        pq.pop();
        if (used[u]) {
            continue;
        }
        used[u]=1;
        ans+=d;
        cnt++;
        for (auto [v,w]:graph[u]) {
            if (!used[v] && w<dist[v]) {
                dist[v]=w;
                pq.emplace(w,v);
            }
        }
    }
    if (cnt!=n) {
        return -1;
    }
    return ans;
}
int main() {
    int n,m;
    cin>>n>>m;
    vector<vector<pair<int,ll>>> graph(m);
    for (int i=0;i<m;i++) {
        int u,v;
        ll w;
        cin>>u>>v>>w;
        graph[u].emplace_back(v,w);
        graph[v].emplace_back(u,w);
    }
    ll ans=solution(graph,n,m);
    cout<<ans<<endl;
    return 0;
}