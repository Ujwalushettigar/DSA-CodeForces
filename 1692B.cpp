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
        set<int> a;
        for(int i=0;i<n;i++)
        {
            int x;
            cin>>x;
            a.insert(x);
        }
        int d=a.size();
        int c=n-d;
        if(c%2==0)
        {
            cout<<d<<endl;
        }
        else
        {
            cout<<d-1<<endl;
        }
    }
    return 0;
}