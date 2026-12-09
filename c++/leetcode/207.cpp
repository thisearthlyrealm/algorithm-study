#include <iostream>
#include <vector>
using namespace std;
bool dfs(int u,vector<vector<int>>& graph,vector<int>& colors) {
    colors[u]=1;
    for (int v:graph[u]) {
        if (colors[v]==1) {
            return false;
        }
        if (colors[v]==0 && !dfs(v,graph,colors)) {
            return false;
        }
    }
    colors[u]=2;
    return true;
}
bool solution(int numCourses,vector<vector<int>>& prerequisites) {
    vector<vector<int>> graph(numCourses);
    for (auto& p : prerequisites) {
        int a = p[0],b = p[1];
        graph[b].push_back(a);
    }
    vector<int> colors(numCourses,0);
    for (int i=0;i<numCourses;i++) {
        if (colors[i]==0 && !dfs(i,graph,colors)) {
            return false;
        }
    }
    return true;
}
int main() {
    vector<vector<int>> p1={{1,0}};
    vector<vector<int>> p2={{1,0},{0,1}};
    cout<<boolalpha<<solution(2,p1)<<" "<<solution(2,p2)<<endl;
    return 0;
}
