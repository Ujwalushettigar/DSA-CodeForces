#include<bits/stdc++.h>
using namespace std;

int dfs(int node,vector<vector<int>>& adj,vector<int>& visit)
{
    if(visit[node])
    {
        return node;
    }
    visit[node]=1;
    return dfs(adj[node][0],adj,visit);
}
int main()
{
    int n;
    cin>>n;
    vector<vector<int>> adj(n+1);
    for(int i=1;i<=n;i++)
    {
        int u;
        cin>>u;
        adj[i].push_back(u);
    }
    for(int i=1;i<=n;i++)
    {
        vector<int> visit(n+1,0);
        cout<<dfs(i,adj,visit)<<" ";
    }
    return 0;
}