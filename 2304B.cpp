#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin >> t;
    while(t--)
    {
        string s;
        cin >> s;
        long long x = 1;
        if(s.back() == 'L')
        {
            cout << -1 << endl;
            continue;
        }
        for(int i=s.length()-1;i>=0;i--)
        {
            if(s[i]=='S')
            {
                x = 2*x+1;
            }
            else
            {
                x++;
            }
        }
        cout << x << endl;
    }
    return 0;
}