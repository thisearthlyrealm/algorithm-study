#include <iostream>
#include <vector>
using namespace std;
int solution(vector<int>& nums) {
    int n=nums.size();
    int num=0;
    for (int i=0;i<n;i++) {
        num+=nums[i];
    }
    int ans=(n+1)*n/2-num;
    return ans;
}
int main() {
    vector<int> nums={9,6,4,2,3,5,7,0,1};
    int ans=solution(nums);
    cout<<ans<<endl;
    return 0;
}