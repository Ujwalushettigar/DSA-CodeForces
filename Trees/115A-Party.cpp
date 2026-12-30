#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin>>n;
    vector<int> a(n+1);
    for(int i=1;i<=n;i++)
    {
        cin>>a[i];
    }
    int res=0;
    for(int i=1;i<=n;i++)
    {
        int curr=i;
        int cnt=0;
        while(curr!=-1)
        {
            cnt++;
            curr=a[curr];
        }
        res=max(res,cnt);
    }
    cout<<res<<endl;
    return 0;
}