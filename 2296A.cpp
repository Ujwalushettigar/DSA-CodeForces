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
        string a,b;
        cin>>a>>b;
        int f=0,c1=0,c2=0;
        for(int i=0;i<n;i++)
        {
            if(i>0 && s[i-1]=='S')
            {
                f^=1;
            }

            c1+=(a[i]-'0')^f;
            c2+=(b[i]-'0')^f;
        }

        if(c1==c2)
            cout<<"YES"<<endl;
        else
            cout<<"NO"<<endl;
    }
}