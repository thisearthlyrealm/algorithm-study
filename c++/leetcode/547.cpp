#include <iostream>
#include <vector>
using namespace std;
void dfs(vector<vector<int>>& grid,vector<int>& vis,int cities,int i) {
    for (int j=0;j<cities;j++) {
        if (grid[i][j] && !vis[j]) {
            vis[j]=1;
            dfs(grid,vis,cities,j);
        }
    }
}
int solution(vector<vector<int>>& isConnected) {
    int n=isConnected.size();
    vector<int> visited(n,0);
    int ans=0;
    for (int i=0;i<n;i++) {
        if (!visited[i]) {
            ans+=1;
            visited[i]=1;
            dfs(isConnected,visited,n,i);
        }
    }
    return ans;
}
int main() {
    vector<vector<int>> isConnected={{1,1,0},{1,1,0},{0,0,1}};
    int ans=solution(isConnected);
    cout<<ans<<endl;
    return 0;
}