#include <iostream>
#include <vector>
using namespace std;
int solution(vector<int>& nums) {
    int n=nums.size();
    if (n==1 || n==2) return 0;
    vector<int> dp(n,0);
    int ans=0;
    for (int i=2;i<n;i++) {
        if (nums[i]-nums[i-1]==nums[i-1]-nums[i-2]) {
            dp[i]=dp[i-1]+1;
            ans+=dp[i];
        }
    }
    return ans;
}
int main() {
    vector<int> nums={1,2,3,4};
    int ans=solution(nums);
    cout<<ans<<endl;
    return 0;
}