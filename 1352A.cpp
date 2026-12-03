#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin>>n;
    for(int i=0;i<n;i++)
    {
        int a;
        cin>>a;
        vector<int> b;
        int c=1;
        while(a)
        {
            int rem=a%10;
            if(rem)
            {
                b.push_back(rem*c);
            }
            a/=10;
            c*=10;
        }
        cout<<b.size()<<endl;
        for(int x:b)
        {
            cout<<x<<" ";
        }
        cout<<endl;
    }
    return 0;
}