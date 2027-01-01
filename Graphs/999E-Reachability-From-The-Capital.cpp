#include<bits/stdc++.h>
using namespace std;

void dfs(int node,vector<vector<int>>& adj,vector<int>& visit,int& cnt)
{
    visit[node]=1;
    cnt++;
    for(auto v:adj[node])
    {
        if(!visit[v])
        {
            dfs(v,adj,visit,cnt);
        }
    }
}
int main()
{
    int n,m,s;
    cin>>n>>m>>s;
    vector<vector<int>> adj(n+1);
    for(int i=0;i<m;i++)
    {
        int u,v;
        cin>>u>>v;
        adj[u].push_back(v);
    }
    vector<int> visit(n+1,0);
    int cnt=0;
    vector<pair<int,int>> ans;
    dfs(s,adj,visit,cnt);
    for(int i=1;i<=n;i++)
    {
        if(!visit[i])
        {
            vector<int> temp=visit;
            int cnt=0;
            dfs(i,adj,temp,cnt);
            ans.push_back({cnt,i});
        }
    }
    sort(ans.rbegin(),ans.rend());
    int res=0;
    for(auto v:ans)
    {
        if(!visit[v.second])
        {
            res++;
            dfs(v.second,adj,visit,cnt);
        }
    }
    cout<<res<<endl;
    return 0;
}