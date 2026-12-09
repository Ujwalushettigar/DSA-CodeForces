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
        int a=0,b=0;
        for(int c:s)
        {
            if(c=='A')
            {
                a++;
            }
            else
            {
                b++;
            }
        }
        if(a>b)
        {
            cout<<'A'<<endl;
        }
        else
        {
            cout<<'B'<<endl;
        }
    }
    return 0;
}