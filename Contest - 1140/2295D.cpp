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
        string s;
        cin>>s;
        long long res=0;
        long long p=1;
        for(int i=1;i<n;i++)
        {
            char a=s[i-1];
            char b=s[i];
            bool flag=false;
            if((a=='L' || a=='R')==(b=='L' || b=='R'))
            {
                flag=true;
            }
            if(flag)
            {
                if(a!=b)
                {
                    res+=p;
                }
                p++;
            }
            else
            {
                p=1;
            }
        }
        cout<<res<<endl;
    }
    return 0;
}