#include <iostream>
#include <cmath>
using namespace std;
int solution(int n) {
    if (n==2) return 1;
    if (n==3) return 2;
    int t=n%3;
    int s=n/3;
    if (t==0) {
        return pow(3,s);
    }else if (t==2) {
        return 2*pow(3,s);
    }else {
        return 4*pow(3,s-1);
    }
}
int main() {
    int n;
    cin>>n;
    int ans=solution(n);
    cout<<ans<<endl;
    return 0;
}