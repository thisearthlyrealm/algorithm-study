#include <iostream>
#include <vector>
using namespace std;
int solution(vector<int>& nums,int target) {
    vector<int> dp(target+1,0);
    dp[0]=1;
    for (int i=1;i<=target;i++) {
        for (int x:nums) {
            if (x<=i) {
                dp[i]+=dp[i-x];
            }
        }
    }
    return dp[target];
}
int main() {
    vector<int> nums={1,2,3};
    int target=4;
    int ans=solution(nums,target);
    cout<<ans<<endl;
    return 0;
}