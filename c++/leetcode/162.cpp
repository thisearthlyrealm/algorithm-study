#include <iostream>
#include <vector>
using namespace std;
int solution_1(vector<int>& nums) {   // 开区间:left 是围栏
    int n=nums.size();
    int left=-1,right=n-1;
    while (left+1<right) {
        int mid=left+(right-left)/2;
        if (nums[mid]>nums[mid+1]) {
            right=mid;
        }else {
            left=mid;
        }
    }
    return right;
}
int solution_2(vector<int>& nums) {   // 闭区间:l,r 都是候选
    int n=nums.size();
    int l=0,r=n-1;
    while (l<r) {
        int mid=l+(r-l)/2;
        if (nums[mid]>nums[mid+1]) {
            r=mid;
        }else {
            l=mid+1;
        }
    }
    return l;
}
int main() {
    vector<int> nums={1,2,3,1};
    int ans_1=solution_1(nums);
    int ans_2=solution_2(nums);
    cout<<ans_1<<","<<ans_2<<endl;
    return 0;
}
