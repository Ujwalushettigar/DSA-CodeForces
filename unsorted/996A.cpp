#include<bits/stdc++.h>
using namespace std;

int main()
{
    long long n;
    cin>>n;
    vector<int> a = {100,20,10,5,1};
    int c=0;
    for(int i=0;i<a.size();i++)
    {
        c+=n/a[i];
        n%=a[i];
    }
    cout<<c<<endl;
    return 0;
}