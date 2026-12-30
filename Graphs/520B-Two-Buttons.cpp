#include<bits/stdc++.h>
using namespace std;

int dfs(int n,int m)
{
    if(m<=n)
    {
        return n-m;
    }
    if(m%2==0)
    {
        return 1+dfs(n,m/2);
    }
    else
    {
        return 1+dfs(n,m+1);
    }
}
int main()
{
    int n,m;
    cin>>n>>m;
    cout<<dfs(n,m)<<endl;
    return 0;
}