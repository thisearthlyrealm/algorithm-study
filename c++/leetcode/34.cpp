#include <iostream>
#include <vector>
using namespace std;
int seekLeft(vector<int> &nums,int target) {
    int left=0;
    int right=nums.size()-1;
    while (left<right) {
        int mid=left+(right-left)/2;
        if (nums[mid]<target) {
            left=mid+1;
        }else {
            right=mid;
        }
    }
    return left;
}
int seekRight(vector<int> &nums,int target) {
    int left=0;
    int right=nums.size()-1;
    while (left<right) {
        int mid=left+(right-left+1)/2;
        if (nums[mid]<=target) {
            left=mid;
        }else {
            right=mid-1;
        }
    }
    return left;
}
int main() {
    vector<int> nums={5,7,7,8,8,10};
    int target=8;
    int ans1=seekLeft(nums,target);
    int ans2=seekRight(nums,target);
    if (ans1<nums.size() && nums[ans1]==target) {
        cout<<"["<<ans1<<","<<ans2<<"]"<<endl;
    }else {
        cout<<"[-1,-1]"<<endl;
    }
}