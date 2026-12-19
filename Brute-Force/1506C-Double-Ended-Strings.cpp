#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        string s,p;
        cin>>s>>p;
        int n=s.length();
        int m=p.length();
        int res=0;
        for(int i=0;i<n;i++)
        {
            for(int j=0;j<m;j++)
            {
                int k=0;
                while(i+k<n && j+k<m && s[i+k]==p[j+k])
                {
                    k++;
                }
                res=max(res,k);
            }
        }
        cout<<n+m-2*res<<endl;
    }
    return 0;
}