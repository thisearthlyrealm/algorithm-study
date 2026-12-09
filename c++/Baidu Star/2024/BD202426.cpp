#include <iostream>
#include <string>
#include <algorithm>
#include <vector>
using namespace std;
string solution(string& c) {
    string rev=c;
    reverse(rev.begin(), rev.end());
    string s0=rev;
    string s2="00"+rev;
    string s4="0000"+rev;
    size_t len=max({s0.size(),s2.size(),s4.size()});
    s0.resize(len,'0');
    s2.resize(len,'0');
    s4.resize(len,'0');
    vector<int> result;
    int carry=0;
    for (size_t i=0;i<len;++i) {
        int sum=(s0[i]-'0')+(s2[i]-'0')+(s4[i]-'0')+carry;
        result.push_back(sum%2);
        carry=sum/2;
    }
    while (carry>0) {
        result.push_back(carry%2);
        carry=carry/2;
    }
    string ans;
    for (int i=result.size()-1;i>=0;--i) {
        ans.push_back(static_cast<char>(result[i]+'0'));
    }
    size_t pos=ans.find_first_not_of('0');
    if (pos==string::npos) {
        return "0";
    }
    return ans.substr(pos);
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string c;
    cin>>c;
    string ans=solution(c);
    cout<<ans<<endl;
    return 0;
}