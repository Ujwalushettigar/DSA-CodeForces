#include<bits/stdc++.h>
using namespace std;

void dfs(int node,vector<vector<int>>& adj,vector<int>& visit)
{
    visit[node]=1;
    for(auto v:adj[node])
    {
        if(!visit[v])
        {
            dfs(v,adj,visit);
        }
    }
}
int main()
{
    int n;
    cin>>n;
    vector<int> a(n+1);
    for(int i=1;i<=n;i++)
    {
        cin>>a[i];
    }
    vector<vector<int>> adj(n+1);
    for(int i=1;i<=n;i++)
    {
        adj[i].push_back(a[i]);
        adj[a[i]].push_back(i);
    }
    vector<int> visit(n+1,0);
    int cnt=0;
    for(int i=1;i<=n;i++)
    {
        if(!visit[i])
        {
            dfs(i,adj,visit);
            cnt++;
        }
    }
    cout<<cnt<<endl;
    return 0;
}