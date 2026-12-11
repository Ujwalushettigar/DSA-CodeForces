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
        long long x;
        cin>>x;
        vector<long long> a(n);
        for(int i=0;i<n;i++)
        {
            cin>>a[i];
        }
        long long p=0;
        string res="";
        bool flag=true;
        for(int i=0;i<n;i++)
        {
            long long m=LLONG_MAX;
            char c='0';
            long long a1=a[i];
            long long a2=a[i]+x;
            long long a3=a[i]*x;
            if(a1>=p && a1<m)
            {
                m=a1;
                c='-';
            }
            if(a2>=p && a2<m)
            {
                m=a2;
                c='+';
            }
            if(a3>=p && a3<m)
            {
                m=a3;
                c='*';
            }
            if(c=='0')
            {
                flag=false;
                break;
            }
            p=m;
            res+=c;
        }
        if(flag)
        {
            cout<<res<<endl;
        }
        else
        {
            cout<<-1<<endl;
        }
    }
    return 0;
}