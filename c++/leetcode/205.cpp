#include <iostream>
#include <string>
#include <unordered_map>
using namespace std;
bool solution(string s,string t) {
    unordered_map<char,char> sp;
    unordered_map<char,char> tp;
    for (int i=0;i<s.length();i++) {
        char x=s[i],y=t[i];
        if ((sp.count(x) && sp[x]!=y) || (tp.count(y) && tp[y]!=x)) {
            return false;
        }
        sp[x]=y;
        tp[y]=x;
    }
    return true;
}
int main() {
    string s="paper",t="title";
    bool ans=solution(s,t);
    cout<<boolalpha<<ans<<endl;
    return 0;
}