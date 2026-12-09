#include <bits/stdc++.h>
using namespace std;
vector<int> solution(vector<int>& a,vector<pair<int,int>>& b) {
    vector<int> ans;
    int n=a.size();
    int m=b.size();
    vector<int> pre(n+1);
    for (int i=1;i<=n;i++) {
        pre[i]=pre[i-1]+a[i-1];
    }
    for (int i=0;i<m;i++) {
        int l=b[i].first;
        int r=b[i].second;
        int cnt=pre[r]-pre[l-1];
        ans.push_back(cnt);
    }
    return ans;
}
int main() {
    int n;
    cin>>n;
    vector<int> a(n);
    for(int i=0;i<n;i++) {
        cin>>a[i];
    }
    int m;
    cin>>m;
    vector<pair<int,int>> b(m);
    for (int i=0;i<m;i++) {
        cin>>b[i].first>>b[i].second;
    }
    vector<int> ans=solution(a,b);
    for (int i=0;i<ans.size();i++) {
        cout<<ans[i]<<endl;
    }
}