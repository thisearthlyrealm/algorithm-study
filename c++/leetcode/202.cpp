#include <iostream>
using namespace std;
int solution_1(int n) {          // 走一步:求各位数字的平方和
    int ans=0;
    while (n>0) {
        int t=n%10;
        n=n/10;
        ans+=t*t;
    }
    return ans;
}
bool solution_2(int n) {
    int slow=solution_1(n);              // 慢指针先走一步
    int fast=solution_1(solution_1(n));  // 快指针先走两步
    while (fast!=1 && fast!=slow) {
        slow=solution_1(slow);           // 慢走一步
        fast=solution_1(solution_1(fast)); // 快走两步
    }
    return fast==1;                      // 快指针到 1 → 快乐;否则是有环 → 不快乐
}
int main() {
    int n;
    cin>>n;
    bool ans=solution_2(n);
    cout<<boolalpha<<ans<<endl;
    return 0;
}
