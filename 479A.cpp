#include<bits/stdc++.h>
using namespace std;

int main()
{
    int a,b,c;
    cin>>a>>b>>c;
    int m=max(max(a+b*c,a*(b+c)),max(max(a*b*c,(a+b)*c),a+b+c));
    cout<<m<<endl;
    return 0;
}