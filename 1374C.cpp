#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        int n;
        cin>>n;
        string s;
        cin>>s;
        stack<char> st;
        int cnt=0;
        for(char c:s)
        {
            if(!st.empty() && c==')' && st.top()=='(')
            {
                st.pop();
            }
            else if(c==')')
            {
                cnt++;
            }
            else
            {
                st.push(c);
            }
        }
        cout<<cnt<<endl;
    }
    return 0;
}