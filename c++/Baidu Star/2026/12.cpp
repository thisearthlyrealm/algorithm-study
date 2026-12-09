#include <iostream>
#include <vector>
#include <queue>
typedef long long ll;
using namespace std;
vector<int> solution(vector<vector<int>>& graph,vector<int>& indegree,int m,int n) {
    queue<int> q;
    for (int i=0;i<=n;i++) {
        if (indegree[i]==0) {
            q.push(i);
        }
    }
    vector<int> order;
    while (!q.empty()) {
        int u=q.front();
        q.pop();
        order.push_back(u);
        for (int v:graph[u]) {
            indegree[v]--;
            if (indegree[v]==0) {
                q.push(v);
            }
        }
    }
    return order;
}
int main() {
    int m,n;
    cin>>n>>m;
    vector<vector<int>> graph(n+1);
    vector<int> indegree(n+1,0);
    for (int i=0;i<m;i++) {
        int u,v;
        cin>>u>>v;
        graph[u].push_back(v);
        indegree[v]++;
    }
    vector<int> order=solution(graph,indegree,m,n);
    if (order.size()!=n) {
        cout<<-1<<endl;
        return 0;
    }
    cout<<"[";
    for (int i=0;i<order.size();i++) {
        if (i!=0) {
            cout<<",";
        }
        cout<<order[i];
    }
    cout<<"]";
    return 0;
}