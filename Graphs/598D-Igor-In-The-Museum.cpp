#include<bits/stdc++.h>
using namespace std;

void dfs(int r,int c,vector<vector<int>>& adj,vector<vector<int>>& visit,int& cnt,int id)
{
    int n=adj.size();
    int m=adj[0].size();
    if(r<0 || r>=n || c<0 || c>=m)
    {
        return;
    }
    if(adj[r][c]==1)
    {
        cnt++;
        return;
    }
    if(visit[r][c]!=0)
    {
        return;
    }
    visit[r][c]=id;
    vector<int> dr={-1,0,1,0};
    vector<int> dc={0,1,0,-1};
    for(int i=0;i<4;i++)
    {
        int nr=r+dr[i];
        int nc=c+dc[i];
        dfs(nr,nc,adj,visit,cnt,id);
    }
}
int main()
{
    int n,m,k;
    cin>>n>>m>>k;
    vector<vector<int>> adj(n,vector<int>(m));
    for(int i=0;i<n;i++)
    {
        for(int j=0;j<m;j++)
        {
            char x;
            cin>>x;
            if(x=='*')
            {
                adj[i][j]=1;
            }
            else
            {
                adj[i][j]=0;
            }
        }
    }
    int cnt=0;
    vector<int> res(1,0);
    int id=1;
    vector<vector<int>> visit(n,vector<int>(m,0));
    for(int i=0;i<n;i++)
    {
        for(int j=0;j<m;j++)
        {
            if(!visit[i][j] && adj[i][j]==0)
            {
                dfs(i,j,adj,visit,cnt,id);
                res.push_back(cnt);
                cnt=0;
                id++;
            }
        }
    }
    while(k--)
    {
        int x,y;
        cin>>x>>y;
        x--;
        y--;
        cout<<res[visit[x][y]]<<endl;
    }
    return 0;
}