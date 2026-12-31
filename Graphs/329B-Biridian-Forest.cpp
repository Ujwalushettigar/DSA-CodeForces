#include<bits/stdc++.h>
using namespace std;

void bfs(vector<vector<char>>& adj,queue<pair<pair<int,int>,int>>& q,vector<vector<int>>& dist,int n,int m)
{
    vector<int> dr={-1,0,1,0};
    vector<int> dc={0,1,0,-1};
    while(!q.empty())
    {
        int r=q.front().first.first;
        int c=q.front().first.second;
        int t=q.front().second;
        q.pop();
        for(int i=0;i<4;i++)
        {
            int nr=r+dr[i];
            int nc=c+dc[i];
            if(nr>=0 && nc>=0 && nr<n && nc<m && adj[nr][nc]!='T' && dist[nr][nc]==-1)
            {
                dist[nr][nc]=t+1;
                q.push({{nr,nc},t+1});
            }
        }
    }
}
int main()
{
    int n,m;
    cin>>n>>m;
    vector<vector<char>> adj(n,vector<char>(m));
    for(int i=0;i<n;i++)
    {
        for(int j=0;j<m;j++)
        {
            cin>>adj[i][j];
        }
    }
    vector<vector<int>> dist(n,vector<int>(m,-1));
    queue<pair<pair<int,int>,int>> q;
    for(int i=0;i<n;i++)
    {
        for(int j=0;j<m;j++)
        {
            if(adj[i][j]=='E')
            {
                q.push({{i,j},0});
                dist[i][j]=0;
            }
        }
    }
    bfs(adj,q,dist,n,m);
    int s;
    for(int i=0;i<n;i++)
    {
        for(int j=0;j<m;j++)
        {
            if(adj[i][j]=='S')
            {
                s=dist[i][j];
            }
        }
    }
    int sum=0;
    for(int i=0;i<n;i++)
    {
        for(int j=0;j<m;j++)
        {
            if(dist[i][j]<=s && dist[i][j]!=-1 && adj[i][j]>='1' && adj[i][j]<='9')
            {
                sum+=adj[i][j]-'0';
            }
        }
    }
    cout<<sum<<endl;
    return 0;
}