#include<bits/stdc++.h>
using namespace std;

void dfs(int node,vector<vector<int>>& adj,vector<int>& visit,int& cost,vector<int>& c)
{
    visit[node]=1;
    if(c[node]<cost)
    {
        cost=c[node];
    }
    for(auto v:adj[node])
    {
        if(!visit[v])
        {
            dfs(v,adj,visit,cost,c);
        }
    }
}
int main()
{
    int n,m;
    cin>>n>>m;
    vector<int> c(n+1);
    for(int i=1;i<=n;i++)
    {
        cin>>c[i];
    }
    vector<vector<int>> adj(n+1);
    for(int i=0;i<m;i++)
    {
        int u,v;
        cin>>u>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> visit(n+1,0);
    int cost=INT_MAX;
    long long sum=0;
    for(int i=1;i<=n;i++)
    {
        if(!visit[i])
        {
            dfs(i,adj,visit,cost,c);
            sum+=cost;
            cost=INT_MAX;
        }
    }
    cout<<sum<<endl;
    return 0;
}