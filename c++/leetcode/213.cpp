#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int solution(vector<int>& nums) {
    int n=nums.size();
    vector<int> dp(n,0);
    dp[0]=nums[0];
    dp[1]=nums[1];
    for (int i=2;i<n;i++) {
        dp[i]=max(nums[i]+dp[i-2],dp[i-1]);
    }
    return dp[n-1];
}
int main() {
    vector<int> nums={1,2,3,1};
    vector<int> a(nums.begin(),nums.end()-1);
    vector<int> b(nums.begin()+1,nums.end());
    int ans=max(solution(a),solution(b));
    cout<<ans<<endl;
    return 0;
}