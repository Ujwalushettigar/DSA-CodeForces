#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin>>n;
    vector<char> v={'c','o','d','e','f','r','s'};
    for(int i=0;i<n;i++)
    {
        char c;
        cin>>c;
        if(find(v.begin(),v.end(),c)!=v.end())
        {
            cout<<"YES"<<endl;
        }
        else
        {
            cout<<"NO"<<endl;
        }
    }
    return 0;
}