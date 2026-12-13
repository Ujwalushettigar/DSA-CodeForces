#include<bits/stdc++.h>
using namespace std;

int main()
{
    string p,q,r;
    cin>>p>>q>>r;
    vector<int> freq(26);
    for(char i:p)
    {
        freq[i-'A']++;
    }
    for(char i:q)
    {
        freq[i-'A']++;
    }
    for(char i:r)
    {
        freq[i-'A']--;
    }
    for(int i=0;i<26;i++)
    {
        if(freq[i]!=0)
        {
            cout<<"NO"<<endl;
            return 0;
        }
    }
    cout<<"YES"<<endl;
    return 0;
}