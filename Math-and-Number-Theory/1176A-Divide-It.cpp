#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        long long n;
        cin>>n;
        int c=0;
        while(n%2==0)
        {
            n/=2;
            c++;
        }
        while(n%3==0)
        {
            n/=3;
            c+=2;
        }
        while(n%5==0)
        {
            n/=5;
            c+=3;
        }
        if(n!=1)
        {
            cout<<-1<<endl;
        }
        else
        {
            cout<<c<<endl;
        }
    }
    return 0;
}