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
    int l=0,r=1;
    int m=1;
    while(r<n)
    {
        if(a[r-1]>=a[r])
        {
            l=r;
        }
        m=max(m,r-l+1);
        r++;
    }
    cout<<m<<endl;
    return 0;
}
