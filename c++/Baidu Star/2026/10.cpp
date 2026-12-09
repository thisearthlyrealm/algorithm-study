#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
typedef long long ll;
class DSU {
private:
    vector<int> parent;
    vector<int> sz;
public:
    DSU(int n) {
        parent.resize(n+1);
        sz.assign(n+1,1);
        for (int i=1;i<=n;i++) {
            parent[i]=i;
        }
    }
    int find(int x) {
        if (parent[x]==x)
            return x;
        return parent[x]=find(parent[x]);
    }
    bool unite(int x,int y) {
        int rx=find(x);
        int ry=find(y);
        if (rx==ry) return false;
        if (sz[rx]<sz[ry]) swap(rx,ry);
        parent[ry]=rx;
        sz[rx]+=sz[ry];
        return true;
    }
};
class Edge {
public:
    int u,v;
    ll w;
    Edge(int u,int v,ll w) :u(u),v(v),w(w){}
};
ll solution(vector<Edge>& edges,int n,int m) {
    sort(edges.begin(),edges.end(),[](const Edge a,const Edge b) {
        return a.w<b.w;
    });
    DSU dsu(n);
    ll ans=0;
    int cnt=0;
    for (auto& edge:edges) {
        if (dsu.unite(edge.u,edge.v)) {
            ans+=edge.w;
            cnt++;
            if (cnt==n-1) {
                return ans;
            }
        }
    }
    return -1;
}
int main() {
    int n,m;
    cin>>n>>m;
    vector<Edge> edges;
    for (int i=0;i<m;i++) {
        int u,v;
        ll w;
        cin>>u>>v>>w;
        edges.emplace_back(u,v,w);
    }
    ll ans=solution(edges,n,m);
    cout<<ans<<endl;
    return 0;
}