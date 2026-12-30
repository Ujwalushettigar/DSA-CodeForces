#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin>>n;
    vector<int> a(n);
    int cnt=0;
    for(int i=0;i<n;i++)
    {
        int x;
        cin>>x;
        if(x==1)
        {
            a[i]=-1;
            cnt++;
        }
        else
        {
            a[i]=1;
        }
    }
    vector<int> dp(n,0);
    dp[0]=a[0];
    for(int i=1;i<n;i++)
    {
        dp[i]=max(a[i],dp[i-1]+a[i]);
    }
    int m=*max_element(dp.begin(),dp.end());
    cout<<cnt+m<<endl;
    return 0;
}