#include<bits/stdc++.h>
using namespace std;

void dfs(int bx,int by,int n,int ax,int ay,vector<vector<int>>& visit)
{
    if(bx<1 || by<1 || bx>n || by>n)
    {
        return;
    }
    if(bx==ax || by==ay || abs(bx-ax)==abs(by-ay))
    {
        return;
    }
    if(visit[bx][by]==1)
    {
        return;
    }
    visit[bx][by]=1;
    vector<int> dr={-1,-1,-1,0,0,1,1,1};
    vector<int> dc={-1,0,1,-1,1,-1,0,1};
    for(int i=0;i<8;i++)
    {
        int nr=bx+dr[i];
        int nc=by+dc[i];
        dfs(nr,nc,n,ax,ay,visit);
    }
}

int main()
{
    int n;
    cin>>n;
    int ax,ay;
    cin>>ax>>ay;
    int bx,by;
    cin>>bx>>by;
    int cx,cy;
    cin>>cx>>cy;
    vector<vector<int>> visit(n+1,vector<int>(n+1,0));
    dfs(bx,by,n,ax,ay,visit);
    if(visit[cx][cy]==1)
    {
        cout<<"YES"<<endl;
    }
    else
    {
        cout<<"NO"<<endl;
    }
    return 0;
}