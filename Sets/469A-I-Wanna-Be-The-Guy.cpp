#include <bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin >> n;
    set<int> s;
    for (int j = 0; j < 2; j++)
    {
        int k;
        cin >> k;                   
        for(int i = 0; i < k; i++)
        {
            int x;
            cin >> x;
            s.insert(x);
        }
    }
    if (s.size() == n)
    {
        cout << "I become the guy." << endl;
    }
    else
    {
        cout << "Oh, my keyboard!" << endl;
    }
    return 0;
}