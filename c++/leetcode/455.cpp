#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;
int solution(vector<int>& g,vector<int>& s) {
    sort(g.begin(),g.end());
    sort(s.begin(),s.end());
    int ans=0;
    int i=0;
    int j=0;
    while (i<g.size()&&j<s.size()) {
        if (s[j]>=g[i]) {
            ans++;
            i++;
            j++;
        }
        j++;
    }
    return ans;
}
int main() {
    vector<int> g={1,2};
    vector<int> s={1,2,3};
    int ans=solution(g,s);
    cout<<ans<<endl;
    return 0;
}