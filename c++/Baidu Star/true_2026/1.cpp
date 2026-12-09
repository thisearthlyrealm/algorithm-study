#include<bits/stdc++.h>
using namespace std;
int solution(vector<int>& a,int n) {
    if (n==5) {
        return accumulate(a.begin(), a.end(),0);
    }
    int ans=0;
    int cnt=0;
    int l=0;
    int b=0;
    int t= *max_element(a.begin(), a.end());
    priority_queue<pair<int,int>> pq;
    for (int i=n-1;i>0;i--) {
        pq.emplace(a[i],i);
        if (a[i]==t) {
            b=i;
            break;
        }
    }
    deque<int> minq;
    deque<int> maxq_left;
    deque<int> maxq_right;
    while (!pq.empty()) {
        auto p = pq.top();
        pq.pop();
        maxq_right.push_back(p.second);
    }
    for (int r=0;r<n;r++) {
        cnt+=a[r];
        if (a[maxq_right.front()]==a[r] && r>=b) {
            maxq_right.pop_front();
        }
        while (!minq.empty() && a[minq.back()]>=a[r]) {
            minq.pop_back();
        }
        minq.push_back(r);
        while (r-l+1>5) {
            cnt-=a[l];
            if (minq.front()==l) {
                minq.pop_front();
            }
            while (!maxq_left.empty() && a[maxq_left.back()]<=a[l]) {
                maxq_left.pop_back();
            }
            maxq_left.push_back(l);
            l++;
        }
        int ans1=cnt;
        ans1-=a[minq.front()];
        if (!maxq_right.empty() && !maxq_left.empty()) {
            ans1+=max(a[maxq_right.front()],a[maxq_left.front()]);
        }else if (!maxq_right.empty()) {
            ans1+=a[maxq_right.front()];
        }else if (!maxq_left.empty()) {
            ans1+=a[maxq_left.front()];
        }
        ans=max(ans1,ans);
    }
    return ans;
}
int main() {
    int T;
    cin>>T;
    vector<int> ans;
    for (int i=0;i<T;i++) {
        int n;
        cin>>n;
        vector<int> a(n);
        for (int j=0;j<n;j++) {
            cin>>a[j];
        }
        int cnt=solution(a,n);
        ans.push_back(cnt);
    }
    for (int an : ans) {
        cout<<an<<endl;
    }
    return 0;
}
