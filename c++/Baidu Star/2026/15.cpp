#include <iostream>
#include <vector>
#include <algorithm>
#include <queue>
using namespace std;

vector<vector<int>> grid;
int n,m;

void dfs1(int i,int j) {
    if (i<0 || i>=n || j<0 || j>=m) {
        return;
    }

    if (grid[i][j]!=1) {
        return;
    }

    grid[i][j]=2;

    dfs1(i+1,j);
    dfs1(i-1,j);
    dfs1(i,j+1);
    dfs1(i,j-1);
}

void dfs0(int i,int j,bool& touch) {
    if (i<0 || i>=n || j<0 || j>=m) {
        return;
    }

    if (grid[i][j]!=0) {
        return;
    }

    if (i==0 || i==n-1 || j==0 || j==m-1) {
        touch=true;
    }

    grid[i][j]=-1;

    dfs0(i+1,j,touch);
    dfs0(i-1,j,touch);
    dfs0(i,j+1,touch);
    dfs0(i,j-1,touch);
}

int solution() {
    int cnt1=0;
    int cnt0_1=0;
    int cnt0_2=0;

    for (int i=0;i<n;i++) {
        for (int j=0;j<m;j++) {

            if (grid[i][j]==1) {
                cnt1++;
                dfs1(i,j);
            }
            else if (grid[i][j]==0) {
                bool touch=false;
                dfs0(i,j,touch);

                if (touch) {
                    cnt0_2++;
                }
                else {
                    cnt0_1++;
                }
            }
        }
    }

    if (cnt1==1 && cnt0_1==1) {
        return 0;
    }
    else if (cnt1==1 && cnt0_1==0) {
        return 1;
    }
    else {
        return -1;
    }
}

int main() {
    while (cin>>n>>m) {

        grid.assign(n,vector<int>(m));

        for (int i=0;i<n;i++) {
            string s;
            cin>>s;

            for (int j=0;j<m;j++) {
                grid[i][j]=s[j]-'0';
            }
        }

        int ans=solution();

        cout<<ans<<endl;
    }

    return 0;
}