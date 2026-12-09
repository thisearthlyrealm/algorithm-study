#include <iostream>
#include <vector>
#include <queue>
#include <string>
using namespace std;
int bfs(vector<vector<char>> &grid,int si,int sj) {
    int n=grid.size();
    int m=grid[0].size();
    vector<vector<int>> dist(n,vector<int>(m,-1));
    queue<pair<int,int>> q;
    int dx[4]={1,-1,0,0};
    int dy[4]={0,0,-1,1};
    dist[si][sj]=0;
    q.emplace(si,sj);
    while (!q.empty()) {
        auto [x,y]=q.front();
        q.pop();
        if (grid[x][y]=='T') {
            return dist[x][y];
        }
        for (int k=0;k<4;k++) {
            int nx=x+dx[k];
            int ny=y+dy[k];
            if (nx<0 || nx>=n || ny<0 || ny>=m) continue;
            if (grid[nx][ny]=='#') continue;
            if (dist[nx][ny]!=-1) continue;
            dist[nx][ny]=dist[x][y]+1;
            q.emplace(nx,ny);
        }
    }
    return -1;
}
int solution(vector<vector<char>>& grid,int n,int m) {
    int sx=-1,sy=-1;
    for (int i=0;i<n;i++) {
        for (int j=0;j<m;j++) {
            if (grid[i][j]=='S') {
                sx=i;
                sy=j;
            }
        }
    }
    return bfs(grid,sx,sy);
}
int main() {
    int n,m;
    cin>>n>>m;
    vector<vector<char>> grid(n,vector<char>(m));
    for (int i=0;i<n;i++) {
        for (int j=0;j<m;j++) {
            cin>>grid[i][j];
        }
    }
    int ans=solution(grid,n,m);
    cout<<ans<<endl;
    return 0;
}