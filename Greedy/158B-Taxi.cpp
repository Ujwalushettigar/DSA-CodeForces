#include<bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin >> n;
    vector<int> a(5,0);
    for(int i=0;i<n;i++)
    {
        int x;
        cin >> x;
        a[x]++;
    }
    int res = a[4] + a[3] + (a[2]+1)/2;
    int rem = a[1] - a[3];
    if(a[2] % 2 == 1)
    {
        rem -= 2;
    }
    if(rem > 0)
    {
        res += (rem + 3) / 4;
    }
    cout << res << endl;
    return 0;
}