#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n,t;
    cin>>n>>t;
    vector<int> a(n);
    for(int i=0;i<n;i++)
    {
        cin>>a[i];
    }
    int l=0,sum=0,res=0;
    for(int i=0;i<n;i++)
    {
        sum+=a[i];
        while(sum>t)
        {
            sum-=a[l];
            l++;
        }
        res=max(res,i-l+1);
    }
    cout<<res<<endl;
    return 0;
}