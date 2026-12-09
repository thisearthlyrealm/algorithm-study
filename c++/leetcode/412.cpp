#include <iostream>
#include <vector>
#include <string>
using namespace std;
vector<string> solution(int n) {
    vector<string> ans;
    for (int i=1;i<=n;i++) {
        if (i%15==0) {
            ans.emplace_back("FizzBuzz");
        }else if (i%3==0) {
            ans.emplace_back("Fizz");
        }else if (i%5==0) {
            ans.emplace_back("Buzz");
        }else {
            ans.push_back(to_string(i));
        }
    }
    return ans;
}
int main() {
    int n=15;
    vector<string> ans=solution(n);
    for (auto& s:ans) {
        cout<<s<<endl;
    }
    return 0;
}
