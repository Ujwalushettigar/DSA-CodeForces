#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        int n,k,q;
        cin>>n>>k>>q;
        long long cnt=0,res=0;
        for(int i=0;i<n;i++)
        {
            int x;
            cin>>x;
            if(x<=q)
            {
                cnt++;
            }
            else
            {
                cnt=0;
            }
            if(cnt>=k)
            {
                res+=cnt-k+1;
            }
        }
        cout<<res<<endl;
    }
    return 0;
}