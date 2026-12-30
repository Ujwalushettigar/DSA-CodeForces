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
    int police=0,crime=0;
    for(int i=0;i<n;i++)
    {
        if(police<=0 && a[i]==-1)
        {
            crime++;
        }
        else if(police>0 && a[i]==-1)
        {
            police--;
        }
        else if(a[i]>=1)
        {
            police+=a[i];
        }
    }
    cout<<crime<<endl;
    return 0;
}