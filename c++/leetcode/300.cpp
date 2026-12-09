#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int solution(vector<int>& nums) {
    int n=nums.size();
    vector<int> dp(n,1);
    for (int i=0;i<n;i++) {
        for (int j=0;j<i;j++) {
            if (nums[j]<nums[i]) {
                dp[i]=max(dp[i],dp[j]+1);
            }
        }
    }
    return *max_element(dp.begin(),dp.end());
}
int main() {
    vector<int> nums={10,9,2,5,3,7,101,18};
    int ans=solution(nums);
    cout<<ans<<endl;
    return 0;
}