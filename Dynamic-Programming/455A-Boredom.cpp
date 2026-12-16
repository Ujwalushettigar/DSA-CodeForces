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
    sort(a.begin(),a.end());
    unordered_map<int,long long> mp;
    for(int i=0;i<n;i++)
    {
        mp[a[i]]++;
    }
    vector<long long> dp(a[n-1]+1,0);
    dp[0]=0;
    if(a[n-1]>=1)
    {
        dp[1]=mp[1];
    }
    for(int i=2;i<=a[n-1];i++)
    {
        dp[i]=max(dp[i-1],dp[i-2]+i*mp[i]);
    }
    cout<<dp[a[n-1]]<<endl;
    return 0;
}