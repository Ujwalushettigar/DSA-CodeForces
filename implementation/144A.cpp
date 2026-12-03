#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n,x=0,y=0;
    cin>>n;
    vector<int> a(n);
    for(int i=0;i<n;i++)
    {
        cin>>a[i];
        if(a[i]>a[x])
        {
            x=i;
        }
        if(a[i]<=a[y])
        {
            y=i;
        }
    }
    cout<<x+n-1-y-(x>y)<<endl;
    return 0;
}