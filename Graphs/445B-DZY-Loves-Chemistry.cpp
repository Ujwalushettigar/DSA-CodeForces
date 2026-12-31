#include<bits/stdc++.h>
using namespace std;

void dfs(int node,vector<vector<int>>& adj,vector<int>& visit,long long& t)
{
    visit[node]=1;
    for(auto v:adj[node])
    {
        if(!visit[v])
        {
            t*=2;
            dfs(v,adj,visit,t);
        }
    }
}
int main()
{
    int n,m;
    cin>>n>>m;
    vector<vector<int>> adj(n+1);
    for(int i=0;i<m;i++)
    {
        int u,v;
        cin>>u>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> visit(n+1,0);
    long long t=1;
    for(int i=1;i<=n;i++)
    {
        if(!visit[i])
        {
            dfs(i,adj,visit,t);
        }
    }
    cout<<t<<endl;
    return 0;
}