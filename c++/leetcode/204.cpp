#include <iostream>
#include <vector>
using namespace std;
int solution(int n) {
    vector<bool> isPrime(n+1,true);
    isPrime[0]=isPrime[1]=false;
    for (int i=2;i*i<=n;i++) {
        if (isPrime[i]) {
            for (int j=i*i;j<=n;j+=i) {
                isPrime[j]=false;
            }
        }
    }
    int ans=0;
    for (int i=2;i<=n;i++) {
        if (isPrime[i]) {
            ans++;
        }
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
