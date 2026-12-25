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
        vector<int> a(n);
        for(int i=0;i<n;i++)
        {
            cin>>a[i];
        }
        int c;
        if(a[0]==a[1] || a[0]==a[2])
        {
            c=a[0];
        }
        else
        {
            c=a[1];
        }
        for(int i=0;i<n;i++)
        {
            if(a[i]!=c)
            {
                cout<<i+1<<endl;
                break;
            }
        }
    }
    return 0;
}