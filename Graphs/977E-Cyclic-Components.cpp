#include<bits/stdc++.h>
using namespace std;

bool dfs(int node,vector<vector<int>>& adj,vector<int>& visit)
{
    visit[node]=1;
    bool check=true;
    if(adj[node].size()!=2)
    {
        check=false;
    }
    for(auto v:adj[node])
    {
        if(!visit[v])
        {
            if(!dfs(v,adj,visit))
            {
                check=false;
            }
        }
    }
    return check;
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
    bool check=true;
    int cnt=0;
    for(int i=1;i<=n;i++)
    {
        if(!visit[i])
        {
            check=dfs(i,adj,visit);
            if(check)
            {
                cnt++;
            }
        }
    }
    cout<<cnt<<endl;
    return 0;
}