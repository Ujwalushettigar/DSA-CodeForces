#include<bits/stdc++.h>
using namespace std;

int main()
{
    int a,b,c;
    cin>>a>>b>>c;
    if((a+b-c)%2 != 0 || (-a+b+c)%2 != 0 || (a-b+c)%2 != 0)
    {
        cout<<"Impossible"<<endl;
        return 0;
    }
    int x=(a+b-c)/2;
    int y=(-a+b+c)/2;
    int z=(a-b+c)/2;
    if(x<0 || y<0 || z<0)
    {
        cout<<"Impossible"<<endl;
        return 0;
    }
    cout<<x<<" "<<y<<" "<<z<<endl;
    return 0;
}