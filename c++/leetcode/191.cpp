#include <iostream>
using namespace std;
int solution(string n) {
    int ans=0;
    while (n) {
        n&=(n-1);
        ans++;
    }
    return ans;
}
int main() {
    int n;
    cin>>n;
    int ans=solution(n);
    cout<<ans<<endl;
    return 0;
}