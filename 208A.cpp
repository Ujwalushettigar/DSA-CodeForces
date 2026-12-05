#include<bits/stdc++.h>
using namespace std;

int main()
{
    string s;
    cin>>s;
    string t;
    int i=0;
    while(i<s.length())
    {
        if(s[i]=='W' && s[i+1]=='U' && s[i+2]=='B')
        {
            i+=3;
            if(t.length()>0)
            {
                t+=' ';
            }
        }
        else
        {
            t+=s[i];
            i++;
        }
    }
    cout<<t<<endl;
    return 0;
}