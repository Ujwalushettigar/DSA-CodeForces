#include<bits/stdc++.h>
using namespace std;

int main()
{
    string s;
    cin>>s;
    string t=s.substr(1);
    if(all_of(t.begin(),t.end(), ::isupper))
    {
        bool a=islower(s[0]);
        transform(s.begin(),s.end(),s.begin(), ::tolower);
        if(a)
        {
            s[0]=toupper(s[0]);
        }
        cout<<s;
    }
    else
    {
        cout<<s;
    }
    return 0;
}