#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin>>n;
    vector<int> a(n);
    for(int i=0;i<n;i++)
    {
        cin>>a[i];
    }
    vector<vector<int>> dp(n+1,vector<int>(3));
    dp[0]={0,0,0};
    int m=INT_MAX;
    for(int i=1;i<=n;i++)
    {
        dp[i][0]=min({dp[i-1][0],dp[i-1][1],dp[i-1][2]})+1;
        if(a[i-1]==1 || a[i-1]==3)
        {
            dp[i][1]=min(dp[i-1][0],dp[i-1][2]);
        }
        else
        {
            dp[i][1]=m;
        }
        if(a[i-1]==2 || a[i-1]==3)
        {
            dp[i][2]=min(dp[i-1][0],dp[i-1][1]);
        }
        else
        {
            dp[i][2]=m;
        }
    }
    cout<<min({dp[n][0],dp[n][1],dp[n][2]})<<endl;
    return 0;
}