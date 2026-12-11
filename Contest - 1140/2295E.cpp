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
        vector<int> x(n),y(n);
        int mx=0,my=0;
        for(int i=0;i<n;i++)
        {
            cin>>x[i]>>y[i];
            mx=max(mx,x[i]);
            my=max(my,y[i]);
        }
        vector<vector<int>> res(mx+1,vector<int>(my+1,0));
        for(int i=0;i<n;i++)
        {
            res[x[i]][y[i]]++;
        }
        for(int i=1;i<=mx;i++)
        {
            for(int j=1;j<=my;j++)
            {
                res[i][j]+=max(res[i-1][j],res[i][j-1]);
            }
        }
        cout<<res[mx][my]<<endl;
    }
    return 0;
}