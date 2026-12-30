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
        int c2=0,c3=0;
        while(n%2==0)
        {
            n/=2;
            c2++;
        }
        while(n%3==0)
        {
            n/=3;
            c3++;
        }
        if(c2>c3 || n!=1)
        {
            cout<<-1<<endl;
            continue;
        }
        if(c2<=c3)
        {
            cout<<2*c3-c2<<endl;
        }
    }
    return 0;
}