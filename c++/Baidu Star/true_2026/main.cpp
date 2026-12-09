#include<bits/stdc++.h>
using namespace std;
int check(vector<pair<int,int>>& ops,int n,int k,int mq,int mid) {
    vector<vector<int>> dp_1(mq+1);
    vector<vector<int>> dp_2(mq+1);
    for (int i=0;i<n;i++) {
        auto [a,b]=ops[i];
        dp_1[a].push_back(b);
        dp_2[a].push_back(i);
    }
    vector<int> dist(mq+1);
    vector<pair<int,int>> dist2(mq+1);
    for (int i=1;i<=mq;i++) {
        int z=0;
        int y=0;
        for (int j=0;j<dp_1[i].size();j++) {
            dist[i]+=dp_1[i][j];
            j=min(dp_2[i][j],z);
            y=max(dp_2[i][j],y);
            dist2.emplace_back(z,y);
        }
    }
    sort(dist2.begin(),dist2.end());
    for (int i=0;i<dist2.size();i++) {
        int r=dist2[i].first;
        int l=dist2[i].second;
    }
}
int main() {
    int n,k;
    cin>>n>>k;
    int mq=0;
    vector<pair<int,int>> ops;
    for (int i=0;i<n;i++) {
        cin>>ops[i].first>>ops[i].second;
        mq=max(mq,ops[i].first);
    }
}