#include<bits/stdc++.h>
using namespace std;

int main()
{
    string s;
    cin>>s;
    int n=s.length();
    stack<int> st;
    st.push(-1);
    int m=0;
    int cnt=1;
    for(int i=0;i<n;i++)
    {
        if(s[i]=='(')
        {
            st.push(i);
        }
        else
        {
            st.pop();
            if(st.empty())
            {
                st.push(i);
            }
            else
            {
                int len=i-st.top();
                if(len>m)
                {
                    m=len;
                    cnt=1;
                }
                else if(len==m)
                {
                    cnt++;
                }
            }
        }
    }
    cout<<m<<" "<<cnt<<endl;
    return 0;
}