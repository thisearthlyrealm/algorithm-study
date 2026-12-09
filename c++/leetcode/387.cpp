#include <iostream>
#include <string>
#include <unordered_map>
#include <climits>
using namespace std;
int solution(string s) {
    unordered_map<char,int> dp;
    for (int i=0;i<s.size();i++) {
        if (dp.count(s[i])) {
            dp[s[i]]=-1;
        }else if (!dp.count(s[i])) {
            dp[s[i]]=i;
        }
    }
    int ans=INT_MAX;
    for (auto& [k,v] : dp) {
        if (v==-1) {
            continue;
        }
        ans=min(ans,v);
    }
    if (ans==INT_MAX) {
        return -1;
    };
    return ans;
}
int main() {
    string s="loveleetcode";
    int ans=solution(s);
    cout<<ans<<endl;
    return 0;
}