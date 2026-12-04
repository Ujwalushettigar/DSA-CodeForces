#include<bits/stdc++.h>
using namespace std;
int main()
{
    const int N = 1000000;

    vector<bool> prime(N + 1, true);

    prime[0] = false;
    prime[1] = false;

    for(int i = 2; i * i <= N; i++)
    {
        if(prime[i])
        {
            for(int j = i * i; j <= N; j += i)
            {
                prime[j] = false;
            }
        }
    }
    long long n;
    cin>>n;
    for(int i=0;i<n;i++)
    {
        long long t;
        cin>>t;
        long long x=sqrt(t);
        if(x*x==t && prime[x])
        {
            cout<<"YES"<<endl;
        }
        else
        {
            cout<<"NO"<<endl;
        }
    }
    return 0;
}