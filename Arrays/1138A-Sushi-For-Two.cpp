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
    int prev=0,curr=1,m=0;
    for(int i=0;i<n;i++)
    {
        if(a[i]==a[i-1])
        {
            curr++;
        }
        else
        {
            prev=curr;
            curr=1;
        }
        m=max(m,2*min(prev,curr));
    }
    cout<<m<<endl;
    return 0;
}