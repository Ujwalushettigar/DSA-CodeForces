#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n,m;
    cin>>n>>m;
    queue<int> q;
    vector<bool> visit(20001,false);
    vector<int> dist(20001,0);
    q.push(n);
    visit[n]=true;
    while(!q.empty())
    {
        int curr=q.front();
        q.pop();
        if(curr==m)
        {
            cout<<dist[curr]<<endl;
            return 0;
        }
        int a=curr*2;
        int b=curr-1;
        if(a>=1 && a<=20000 && !visit[a])
        {
            visit[a]=true;
            dist[a]=dist[curr]+1;
            q.push(a);
        }
        if(b>=1 && b<=20000 && !visit[b])
        {
            visit[b]=true;
            dist[b]=dist[curr]+1;
            q.push(b);
        }
    }
    return 0;
}