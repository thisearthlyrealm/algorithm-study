#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
#include <queue>
typedef long long ll;
using namespace std;
ll solution(vector<vector<int>>& graph,vector<int>& indegrees,int N) {
    ll ans=0;
    int curMin=N+1;
    priority_queue<int> q;
    for (int i=1;i<=N;i++) {
        if (indegrees[i]==0) {
            q.push(i);
        }
    }
    while (!q.empty()) {
        int u=q.top();
        q.pop();
        curMin=min(curMin,u);
        ans+=curMin;
        for (int v:graph[u]) {
            indegrees[v]--;
            if (indegrees[v]==0) {
                q.push(v);
            }
        }
    }
    return ans;
}
int main() {
    vector<ll> ans;
    int T;
    cin>>T;
    for (int i=0;i<T;i++) {
        ll N,M;
        cin>>N>>M;
        vector<vector<int>> graph(N+1);
        vector<int> indegrees(N + 1);
        for (int j=0;j<M;j++) {
            ll A,B;
            cin>>A>>B;
            graph[A].push_back(B);
            indegrees[B]+=1;
        }
        ll cnt=solution(graph,indegrees,N);
        ans.push_back(cnt);
    }
    for (int i=0;i<ans.size();i++) {
        cout<<ans[i]<<endl;
    }
    return 0;
}