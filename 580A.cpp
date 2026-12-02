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
    int m=1;
    int l=0,r=1;
    while(r<n)
    {
        if(a[r-1]<=a[r])
        {
            r++;
        }
        else
        {
            l=r;
            r=l+1;
        }
        m=max(m,r-l);
    }
    cout<<m<<endl;
    return 0;
}