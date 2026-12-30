#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        int a,b;
        cin>>a>>b;
        int xk,yk,xq,yq;
        cin>>xk>>yk>>xq>>yq;
        vector<pair<int,int>> dir = {{a,b},{a,-b},{-a,b},{-a,-b},
                                     {b,a},{b,-a},{-b,a},{-b,-a}};
        set<pair<int,int>> st1,st2;
        for(auto d:dir)
        {
            int x=xk+d.first;
            int y=yk+d.second;
            st1.insert({x,y});

            x=xq+d.first;
            y=yq+d.second;
            st2.insert({x,y});
        }                     
        int res=0;
        for(auto pos:st1)
        {
            if(st2.find(pos)!=st2.end())
            {
                res++;
            }
        }
        cout<<res<<endl;      
    }
    return 0;  
}