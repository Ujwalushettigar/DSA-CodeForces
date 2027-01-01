#include<bits/stdc++.h>
using namespace std;

bool isCyclic(int src,vector<vector<int>>& adj,vector<int>& visit)
{
    bool check=false;
    queue<pair<int,int>> q;
    q.push({src,-1});
    visit[src]=1;
    while(!q.empty())
    {
        int node=q.front().first;
        int parent=q.front().second;
        q.pop();
        for(auto v:adj[node])
        {
            if(!visit[v])
            {
                visit[v]=1;
                q.push({v,node});
            }
            else if(parent!=v)
            {
                check=true;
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
    bool check=isCyclic(1,adj,visit);
    for(int i=1;i<=n;i++)
    {
        if(!visit[i])
        {
            cout<<"NO"<<endl;
            return 0;
        }
    }
    if(check && m==n)
    {
        cout<<"FHTAGN!"<<endl;
    }
    else
    {
        cout<<"NO"<<endl;
    }
    return 0;
}