#include <iostream>
#include <vector>
using namespace std;
int dirs[8][2]={{-1,-1},{-1,0},{-1,1},{0,-1},{0,1},{1,-1},{1,0},{1,1}};
vector<vector<int>> solution(vector<vector<int>>& board) {
    int m=board.size(),n=board[0].size();
    vector<vector<int>> dp(m+2,vector<int>(n+2,0));       // 改①:多一圈 padding
    for (int i=0;i<m;i++) {
        for (int j=0;j<n;j++) {
            dp[i+1][j+1]=board[i][j];                     // 改②:整块拷进中心,不再漏行列
        }
    }
    for (int i=1;i<=m;i++) {
        for (int j=1;j<=n;j++) {
            int live=0;
            for (auto& d:dirs) {
                int ni=i+d[0],nj=j+d[1];
                if (dp[ni][nj]==1 || dp[ni][nj]==-1) {    // 改③:将死的 -1 本轮还算活
                    live++;
                }
            }
            if (dp[i][j]==1) {
                if (live<2 || live>3) {                   // 改④:数完 8 个才判活细胞死活
                    dp[i][j]=-1;
                }
            }else if (dp[i][j]==0 && live==3) {           // 死细胞恰好 3 邻居 → 复活标记 2
                dp[i][j]=2;
            }
        }
    }
    vector<vector<int>> ans(m,vector<int>(n,0));
    for (int i=1;i<=m;i++) {
        for (int j=1;j<=n;j++) {
            if (dp[i][j]==1 || dp[i][j]==2) {             // 改⑤:解码时 1 和 2 都算活
                ans[i-1][j-1]=1;
            }
        }
    }
    return ans;
}
int main() {
    vector<vector<int>> board={{0,1,0},{0,0,1},{1,1,1},{0,0,0}};
    vector<vector<int>> ans=solution(board);
    cout<<"[";
    for (int i=0;i<ans.size();i++) {
        if (i!=0) cout<<",";
        cout<<"[";
        for (int j=0;j<ans[i].size();j++) {
            if (j!=0) cout<<",";
            cout<<ans[i][j];
        }
        cout<<"]";
    }
    cout<<"]";
}
