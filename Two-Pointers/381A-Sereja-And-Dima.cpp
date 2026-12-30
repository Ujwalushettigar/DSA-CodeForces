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
    int l=0,r=n-1;
    int s=0,d=0;
    int turn=0;
    while(l<=r)
    {
        int x;
        if(a[l]>a[r])
        {
            x=a[l];
            l++;
        }
        else 
        {
            x=a[r];
            r--;
        }
        if(turn%2==0)
        {
            s+=x;
        }
        else
        {
            d+=x;
        }
        turn++;
    }
    cout<<s<<" "<<d<<endl;
    return 0;
}