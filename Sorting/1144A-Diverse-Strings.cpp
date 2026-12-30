#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        string s;
        cin>>s;
        int n=s.length();
        sort(s.begin(),s.end());
        bool check=true;
        for(int i=1;i<n;i++)
        {
            if(s[i]-s[i-1]!=1)
            {
                check=false;
                break;
            }
        }
        if(check)
        {
            cout<<"Yes"<<endl;
        }
        else
        {
            cout<<"No"<<endl;
        }
    }
    return 0;
}