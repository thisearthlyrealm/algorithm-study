#include <iostream>
#include <vector>
#include <climits>
#include <algorithm>
using namespace std;
void sum_2dp(vector<vector<long long>> &a,int n) {
    for (int i=1;i<=n;i++) {
        for (int j=1;j<=n;j++) {
            a[i][j]+=a[i-1][j]+a[i][j-1]-a[i-1][j-1];
        }
    }
}
long long query(vector<vector<long long>>& a,int x1,int y1,int x2,int y2) {
    return a[x2][y2]-a[x1-1][y2]-a[x2][y1-1]+a[x1-1][y1-1];
}
long long get_W(vector<vector<long long>>& a,int i,int j,int n) {
    return query(a,1,i,i,j-1)+query(a,i+1,j,j,n);
}
long long solution(vector<vector<long long>>& a,int n) {
    vector<vector<long long>> dp(n+2,vector<long long>(n+2,0));
    for (int len=2;len<=n;len+=2) {
        for (int l=1;l+len-1<=n;l++) {
            int r=l+len-1;
            dp[l][r]=LLONG_MAX;
            for (int k=l+1;k<=r;k+=2) {
                long long left=0;
                long long right=0;
                if (l+1<=k-1) {
                    left=dp[l+1][k-1];
                }
                if (k+1<=r) {
                    right=dp[k+1][r];
                }
                long long w=get_W(a,l,k,n);
                dp[l][r]=min(dp[l][r],w+left+right);
            }
        }
    }
    return dp[1][n];
}
int main() {
    int n;
    cin>>n;
    vector<vector<long long>> a(n+1,vector<long long>(n+1,0));
    for (int i=1;i<=n;i++) {
        for (int j=i;j<=n;j++) {
            cin>>a[i][j];
        }
    }
    sum_2dp(a,n);
    long long ans=solution(a,n);
    cout<<ans<<endl;
    return 0;
}
