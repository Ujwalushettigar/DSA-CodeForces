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
        bool check=true;
        int n=s.length();
        if(s[0]==s[n-1])
        {
            cout<<"NO"<<endl;
            continue;
        }
        unordered_map<char,char> mp;
        mp[s[0]]='(';
        mp[s[n-1]]=')';
        char mid='A'+'B'+'C'-s[0]-s[n-1];
        int cnt=count(s.begin(),s.end(),s[0]);
        if(cnt==n/2)
        {
            mp[mid]=')';
        }
        else
        {
            mp[mid]='(';
        }
        stack<char> st;
        for(int i=0;i<n;i++)
        {
            if(mp[s[i]]=='(')
            {
                st.push('(');
            }
            else
            {
                if(st.empty())
                {
                    check=false;
                    break;
                }
                st.pop();
            }
        }
        if(check && st.empty())
        {
            cout<<"YES"<<endl;
        }
        else
        {
            cout<<"NO"<<endl;
        }
    }
}