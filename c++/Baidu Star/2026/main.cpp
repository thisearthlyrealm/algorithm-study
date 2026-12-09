#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> graph;
vector<int> vis;

void dfs(int u){
    vis[u]=1;

    for(int v:graph[u]){
        if(!vis[v]){
            dfs(v);
        }
    }
}

int main(){
    int n=4;
    graph.assign(n+1,{});
    vis.assign(n+1,0);

    graph[1]={2,3};
    graph[2]={1,4};
    graph[3]={1};
    graph[4]={2};

    dfs(1);

    return 0;
}