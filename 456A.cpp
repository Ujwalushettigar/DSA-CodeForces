#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<int,int>> v(n); 
    for (auto &p : v)
    {
        cin >> p.first >> p.second;
    } 
    sort(v.begin(), v.end());            
    for (int i = 1; i < n; i++) 
    {
        if (v[i].second < v[i-1].second) 
        {   
            cout << "Happy Alex"<<endl;
            return 0;
        }
    }
    cout << "Poor Alex"<<endl;
    return 0;
}