#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n,k;
    cin>>n>>k;
    int a=1200,b=1440;
    int c=b-k-a;
    int d=0;
    int v=0;
    for(int i=1;i<=n;i++)
    {
        if(d+5*i<=c)
        {
            d+=5*i;
            v++;
        }
        else
        {
            break;
        }
    }
    cout<<v<<endl;
    return 0;
}