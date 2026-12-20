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
        int i=3;
        while(n%i==0)
        {
            i=i*2+1;
        }
        cout<<n/i<<endl;
    }
    return 0;
}