#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    string s;
    cin>>n>>s;
    string a=s.substr(0,n);
    string b=s.substr(n,n);
    sort(a.begin(),a.end());
    sort(b.begin(),b.end());
    bool g=true,f=true;
    for(int i=0;i<n;i++)
    {
        if(a[i]<=b[i])
        {
            g=false;
        }
        if(a[i]>=b[i])
        {
            f=false;
        }
    }
    if(g || f)
    {
        cout<<"YES"<<endl;
    }
    else
    {
        cout<<"NO"<<endl;
    }
    return 0;
}