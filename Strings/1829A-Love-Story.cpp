#include<bits/stdc++.h>
using namespace std;
int main()
{
    int n;
    cin>>n;
    string t="codeforces";
    for(int i=0;i<n;i++)
    {
        string s;
        cin>>s;
        int cnt=0;
        for(int j=0;j<s.length();j++)
        {
            if(s[j]!=t[j])
            {
                cnt++;
            }
        }
        cout<<cnt<<endl;
    }
    return 0;
}