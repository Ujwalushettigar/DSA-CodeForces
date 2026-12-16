#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n,k,l,c,d,p,nl,np;
    cin>>n>>k>>l>>c>>d>>p>>nl>>np;
    int cnt=0;
    int t=k*l;
    int y=c*d;
    int x=t/nl;
    int z=p/np;
    cnt=min(x,min(y,z));
    cout<<cnt/n<<endl;
    return 0;
}