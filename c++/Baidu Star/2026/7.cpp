#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
vector<int> solution(int n,vector<int>& a) {
    vector<int> ans_1;
    vector<int> ans_2;
    int max=*max_element(a.begin(),a.end());
    for (int i=0;i<n;++i) {
        if (a[i]==max) {
            ans_2.push_back(i);
        }
    }
    int sum=0;

    for (int i=0;i<n;i++) {
        if (a[i]==-1) {
            ans_1.push_back(i);
        }else {
            sum+=a[i];
        }
    }
    vector<int> ans;
    int random=n-sum;
    if (ans_2.size()==1 && random<=ans_1.size()*(max-1)) {
        ans.insert(ans.end(),ans_2.begin(),ans_2.end());
    }
    if (random>max) {
        ans.insert(ans.end(),ans_1.begin(),ans_1.end());
    }
    return ans;
}
int main() {
    int n;
    cin>>n;
    vector<int> a(n);
    for (int i=0;i<n;++i) {
        cin>>a[i];
    }
    vector<int> ans=solution(n,a);
    cout<<"[";
    for (int i=0;i<n;i++) {
        if (i!=0) {
            cout<<',';
            cout<<a[i];
        }
    }
    cout<<"]";
}