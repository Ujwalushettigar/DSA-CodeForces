#include<bits/stdc++.h>
using namespace std;

int main()
{
    string s;
    cin>>s;
    stack<char> st;
    st.push(s[0]);
    for(int i=1;i<s.length();i++)
    {
        if(!st.empty() && st.top()==s[i])
        {
            st.pop();
        }
        else
        {
            st.push(s[i]);
        }
    }
    string t;
    while(!st.empty())
    {
        char p=st.top();
        t+=p;
        st.pop();
    }
    reverse(t.begin(),t.end());
    cout<<t<<endl;
    return 0;
}