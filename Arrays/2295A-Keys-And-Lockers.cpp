#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        int n;
        cin>>n;
        int res=INT_MAX;
        for(int i=0;i<n;i++)
        {
            int x;
            cin>>x;
            if(x%3!=2)
            {
                res=min(res,x);
            }
        }
        if(res==INT_MAX)
        {
            cout<<-1<<endl;
        }
        else
        {
            cout<<res<<endl;
        }
    }
    return 0;
}