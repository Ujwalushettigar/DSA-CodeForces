#include<bits/stdc++.h>
using namespace std;
void dfs(int r,int c,int n,vector<string>& adj)
{
    if(r<0 || c<0 || r>=2 || c>=n)
    {
        return;
    }
    if(adj[r][c]=='1')
    {
        return;
    }
    adj[r][c]='1';
    vector<int> dr={-1,-1,-1,0,0,1,1,1};
    vector<int> dc={-1,0,1,-1,1,-1,0,1};
    for(int i=0;i<8;i++)
    {
        int nr=r+dr[i];
        int nc=c+dc[i];
        dfs(nr,nc,n,adj);
    }
}
int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        int n;
        cin>>n;
        vector<string> adj(2);
        for(int i=0;i<2;i++)
        {
            cin>>adj[i];
        }
        dfs(0,0,n,adj);
        if(adj[1][n-1]=='1')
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