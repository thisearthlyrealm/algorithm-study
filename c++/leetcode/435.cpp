#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int solution(vector<vector<int>>& intervals) {
    sort(intervals.begin(), intervals.end(),[](const vector<int>& a, const vector<int>& b) {
        if (a[0]!=b[0]) return a[0]<b[0];
        return a[1]>b[1];
    });
    int right=0;
    int ans=0;
    for (auto& interval : intervals) {
        int a=interval[0],b=interval[1];
        if (a<right) {
            ans+=1;
        }else {
            right=b;
        }
    }
    return ans;
}
int main() {
    vector<vector<int>> intervals={{1,2},{2,3},{3,4},{1,3}};
    int ans=solution(intervals);
    cout<<ans<<endl;
    return 0;
}