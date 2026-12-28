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
        long long num=0,cnt=0;
        for(int i=1;i<=9;i++)
        {
            num=i;
            while(num<=n)
            {
                cnt++;
                num=num*10+i;
            }
        }
        cout<<cnt<<endl;
    }
    return 0;
}