#include <algorithm>
#include <iostream>
#include <string>
using namespace std;
bool solution(string s,string t) {
    sort(s.begin(),s.end());
    sort(t.begin(),t.end());
    if (s==t) return true;
    return false;
}
int main() {
    string s,t;
    cin>>s>>t;
    bool ans=solution(s,t);
    cout<<boolalpha<<ans<<endl;
    return 0;
}