#include <iostream>
using namespace std;
int solution(int n) {
    if (n==1) return 1;
    if (n==0) return 0;
    int a=0;
    int b=1;
    int i=2;
    while (i<=n) {
        int t=a;
        a=b;
        b+=t;
        i++;
    }
    return b;
}
int main() {
    int n;
    cin>>n;
    int ans=solution(n);
    cout<<ans;
    return 0;
}