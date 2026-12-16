#include<bits/stdc++.h>
using namespace std;

int main()
{
    string s;
    cin>>s;
    unordered_set<char> mp={'H','Q','9'};
    for(char c:s)
    {
        if(mp.find(c)!=mp.end())
        {
            cout<<"YES"<<endl;
            return 0;
        }
    }
    cout<<"NO"<<endl;
    return 0;
}