#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;
int solution(vector<vector<int>>& points) {
    sort(points.begin(), points.end(),[](const vector<int>& a,const vector<int>& b) {
        if (a[0]!=b[0]) return a[0]<b[0];
        return a[1]<b[1];
    });
    int ans=0;
    int right=0;
    for (auto& p : points) {
        int x=p[0],y=p[1];
        if (x>right) {
            ans+=1;
            right=y;
        }
    }
    return ans;
}
int main() {
    vector<vector<int>> points={{10,16},{2,8},{1,6},{7,12}};
    int ans=solution(points);
    cout<<ans<<endl;
    return 0;
}