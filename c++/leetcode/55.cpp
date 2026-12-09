#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

bool solution(vector<int>& nums) {
    int n=nums.size();
    int result=0;
    for (int i=0;i<n;i++) {
        if (i>result) {
            return false;
        }
        result=max(result,i+nums[i]);
    }
    return true;
}
int main() {
    vector<int> nums={3,2,1,0,4};
    bool ans=solution(nums);
    cout<<boolalpha<<ans<<endl;
}