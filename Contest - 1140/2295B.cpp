#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        int n;
        cin>>n;
        vector<int> p(n);
        unordered_map<int,int> mp;
        for(int i=0;i<n;i++)
        {
            cin>>p[i];
            mp[p[i]]=i+1;
        }
        long long sum=0;
        int j=1;
        for(int i=n;i>=1;i--)
        {
            sum+=abs(mp[i]-j);
            j=mp[i];
        }
        cout<<sum<<endl;
    }
    return 0;
}