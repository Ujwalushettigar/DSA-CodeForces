#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        long long n,s;
        cin>>n>>s;
        long long sum=n*(n+1)/2;
        if(s<sum)
        {
            cout<<-1<<endl;
            continue;
        }
        long long rem=s-sum;
        long long q=rem/n;
        long long r=rem%n;
        for(int i=1;i<=n;i++)
        {
            long long x=i+q;
            if(i>n-r)
            {
                x++;
            }
            cout<<x<<" ";
        }
        cout<<endl;
    }
    return 0;
}