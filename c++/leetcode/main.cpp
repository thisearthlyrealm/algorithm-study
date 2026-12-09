#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
#include <set>
#include <climits>
using namespace std;
multiset<int> big;
multiset<int> small;
int limit=m+1;
int sum_big=0;
void add_len(int x,int limit,multiset<int>& small,multiset<int>& big,long long& sum_big) {
    if (big.size()<limit) {
        big.insert(x);
        sum_big+=x;
        return;
    }
    if (x>*big.begin()) {
        int y=*big.begin();
        big.erase(big.begin());
        sum_big-=y;
        small.insert(y);
        big.insert(x);
        sum_big+=x;
    }else {
        small.insert(x);
    }
}
void erase_len(int x,int limit,multiset<int>& small,multiset<int>& big,long long& sum_big) {
    auto it=big.find(x);
    if (it!=big.end()) {
        big.erase(it);
        sum_big-=x;
        if (big.size()<limit && !small.empty()) {
            auto jt=prev(small.end());
            int y=*jt;
            small.erase(jt);
            big.insert(y);
            sum_big+=y;
        }
    }else {
        it=small.find(x);
        if (it!=small.end()) {
            small.erase(it);
        }
    }
}
void add(int pos,set<pair<int,int>>& seg) {
    int L=pos,R=pos;
    auto it1=seg.lower_bound({pos+1,-1});
    bool has_right=false;
    if (it1!=seg.end() && it1->first==pos+1) {
        has_right=true;
        R=it1->second;
    }
    bool has_left=false;
    if (it1!=seg.begin()) {
        auto it2=prev(it1);
        if (it2->second==pos-1) {
            has_left=true;
            L=it2->first;
        }
    }
    if (has_left) {
        auto it2=prev(it1);
        seg.erase(it2);
        erase_len(it2->second-it2->first,limit,small,big,sum_big);
    }
    if (has_right) {
        seg.erase(it1);
        erase_len(it1->second-it1->first,limit,small,big,sum_big);
    }
    seg.insert({L,R});
    add_len(L-R+1,limit,seg,big,sum_big);
}
void remove(int pos,set<pair<int,int>>& seg) {
    auto it=seg.upper_bound({pos,INT_MAX});
    if (it==seg.begin()) {
        return;
    }
    it=prev(it);
    if (it->second<pos) {
        return;
    }
    int L=it->first,R=it->second;
    seg.erase(it);
    erase_len(it->second-it->first,L,seg,big,sum_big);
    if (L<pos) {
        seg.insert({L,pos-1});
        add_len(L-pos,m,seg,big,sum_big);
    }
    if (pos<R) {
        seg.insert({pos+1,R});
        add_len(L-pos,m,seg,big,sum_big);
    }
}

vector<int> get_length(vector<int>& active) {
    vector<int> ans;
    int length=0;
    for (int i=0;i<active.size();i++) {
        if (active[i]) {
            length++;
        }else {
            if (length!=0) {
                ans.push_back(length);
            }
            length=0;
        }
    }
    if (length!=0) {
        ans.push_back(length);
    }
    return ans;
}
bool check(vector<int>active,int m,int k) {
    vector<int>list_length=get_length(active);
    sort(list_length.begin(),list_length.end(),greater<int>());
    int cnt=min((int)list_length.size(),m+1);
    return accumulate(list_length.begin(),list_length.begin()+cnt,0)>=k;
}
int solution(int n,int m,int k,vector<int>& a) {
    vector<pair<int,int>> b;
    for (int i=0;i<n;i++) {
        b.emplace_back(a[i],i);
    }
    sort(b.begin(),b.end());
    vector<int> active(n,0);
    int ans=INT_MAX;
    int l=0;
    for (int r=0;r<n;r++) {
        auto& pos=b[r].second;
        active[pos]=1;
        while (check(active,m,k)) {
            ans=min(ans,b[r].first-b[l].first);
            active[b[l].second]=0;
            l+=1;
        }
    }
    return ans;
}
int main() {
    int n,m,k;
    cin>>n>>m>>k;
    vector<int> a(n);
    for (int i=0;i<n;i++) {
        cin>>a[i];
    }
    int ans=solution(n,m,k,a);
    cout<<ans<<endl;
    return 0;
}