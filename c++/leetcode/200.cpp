#include <iostream>
#include <vector>
using namespace std;
void bfs(vector<vector<char>> &grid,int i,int j) {
    if (i<0 || i>=grid.size() || j<0 || j>=grid[0].size() || grid[i][j]!='1') {
        return;
    }
    grid[i][j]='2';
    bfs(grid,i+1,j);
    bfs(grid,i-1,j);
    bfs(grid,i,j+1);
    bfs(grid,i,j-1);
}
int solution(vector<vector<char>>& grid) {
    int ans=0;
    for (int i=0;i<grid.size();i++) {
        for (int j=0;j<grid[0].size();j++) {
            if (grid[i][j]=='1') {
                ans++;
                bfs(grid,i,j);
            }
        }
    }
    return ans;
}
int main() {
    vector<vector<char>> grid=
    {{'1','1','1','1','0'},
     {'1','1','0','1','0'},
     {'1','1','0','0','0'},
     {'0','0','0','0','0'}};
    int ans=solution(grid);
    cout<<ans<<endl;
    return 0;
}