#include <bits/stdc++.h>
using namespace std;
int solution(vector<vector<int>>& grid,int n) {
    vector<vector<int>> pre(n+1,vector<int>(n+1,0));
    for (int i=1;i<=n;i++) {
        for (int j=1;j<=n;j++) {
            pre[i][j]=pre[i][j]+pre[i-1][j]+pre[i][j-1]-pre[i-1][j-1]+grid[i-1][j-1];
        }
    }
    int ans=INT_MIN;
    for (int top=1;top<=n;top++) {
        for (int button=top;button<=n;button++) {
            vector<int> dist(n+1,0);
            for (int i=1;i<n;i++) {
                dist[i]=pre[button][i]-pre[top-1][i]-pre[button][i-1]+pre[top-1][i-1];
            }
            int pre_ans=INT_MIN;
            int cur=0;
            for (int i=1;i<=n;i++) {
                cur=max(dist[i],cur+dist[i]);
                pre_ans=max(pre_ans,cur);
            }
            ans=max(ans,pre_ans);
        }
    }
    return ans;
}
int main(){
    int n;
    cin>>n;
    vector<vector<int>> grid(n,vector<int>(n,0));
    for (int i=0;i<n;i++){
        for (int j=0;j<n;j++){
            cin>>grid[i][j];
        }
    }
    int ans=solution(grid,n);
    cout<<ans<<endl;
    return 0;
}