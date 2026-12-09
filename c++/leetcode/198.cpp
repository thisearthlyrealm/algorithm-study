#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int solution(vector<int>& nums) {
    int n=nums.size();
    vector<int> dp(n,0);
    dp[0]=nums[0];
    dp[1]=max(nums[0],nums[1]);
    for(int i=2;i<n;i++) {
        dp[i]=max(dp[i-1],dp[i-2]+nums[i]);
    }
    return dp[n-1];
}
int main() {
    vector<int> nums={2,7,9,3,1};
    int ans=solution(nums);
    cout<<ans<<endl;
    return 0;
}