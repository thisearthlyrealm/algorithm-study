#include<iostream>
#include <vector>
#include <algorithm>
using namespace std;
typedef long long ll;
ll solution(ll n,ll k,ll s,vector<pair<ll,ll>>& a) {
    sort(a.begin(),a.end());
    for (int i=0;i<n;i++) {
        if (s>=a[i].first) {
            s+=a[i].second;
        }else {
            while (s<a[i].first && k>0) {
                s=s<<1;
                k--;
            }
            if (s<a[i].first){
                return s;
            }else {
                s+=a[i].second;
            }
        }
    }
    while (k>0) {
        s*=2;
        k--;
    }
    return s;
}
int main() {
    ll n,k,s;
    cin>>n>>k>>s;
    vector<pair<ll,ll>> a(n);
    for (int i=0;i<n;i++) {
        cin>>a[i].first>>a[i].second;
    }
    ll ans=solution(n,k,s,a);
    cout<<ans<<endl;
    return 0;
}