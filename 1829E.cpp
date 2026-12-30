#include<bits/stdc++.h>
using namespace std;

void dfs(int r,int c,vector<vector<int>>& adj,int& sum,int n,int m)
{
    if(r<0 || c<0 || r>=n || c>=m)
    {
        return;
    }
    if(adj[r][c]==0)
    {
        return;
    }
    sum+=adj[r][c];
    adj[r][c]=0;
    vector<int> dr={-1,0,+1,0};
    vector<int> dc={0,+1,0,-1};
    for(int i=0;i<4;i++)
    {
        int nr=r+dr[i];
        int nc=c+dc[i];
        dfs(nr,nc,adj,sum,n,m);
    }
}
int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        int n,m;
        cin>>n>>m;
        vector<vector<int>> adj(n,vector<int>(m));
        for(int i=0;i<n;i++)
        {
            for(int j=0;j<m;j++)
            {
                cin>>adj[i][j];
            }
        }
        int sum=0;
        int ma=0;
        for(int i=0;i<n;i++)
        {
            for(int j=0;j<m;j++)
            {
                if(adj[i][j]!=0)
                {
                    dfs(i,j,adj,sum,n,m);
                    if(ma<sum)
                    {
                        ma=sum;
                    }
                    sum=0;
                }
            }
        }
        cout<<ma<<endl;
    }
}