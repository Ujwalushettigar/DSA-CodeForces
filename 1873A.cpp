#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin>>n;
    string t="abc";
    while(n--)
    {
        string s;
        cin>>s;
        bool check=false;
        for(int i=0;i<3;i++)
        {
            if(s[i]==t[i])
            {
                check=true;
                break;
            }
        }
        if(check)
        {
            cout<<"YES"<<endl;
        }
        else
        {
            cout<<"NO"<<endl;
        }
    }
    return 0;
}