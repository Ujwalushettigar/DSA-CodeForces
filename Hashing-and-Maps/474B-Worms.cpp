#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin>>n;
    vector<int> a(n);
    for(int i=0;i<n;i++)
    {
        cin>>a[i];
    }
    int m;
    cin>>m;
    vector<int> q(m);
    for(int i=0;i<m;i++)
    {
        cin>>q[i];
    }
    unordered_map<int,int> mp;
    int l=0;
    for(int i=0;i<n;i++)
    {
        for(int k=0;k<a[i];k++)
        {
            l++;
            mp[l]=i+1;
        }
    }
    for(int i=0;i<m;i++)
    {
        cout<<mp[q[i]]<<endl;
    }
    return 0;
}