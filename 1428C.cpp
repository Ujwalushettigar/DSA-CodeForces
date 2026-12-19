#include<bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin>>t;
    while(t--)
    {
        string s;
        cin>>s;
        int n=s.length();
        stack<char> st;
        for(int i=0;i<n;i++)
        {
            if(s[i]=='A')
            {
                st.push('A');
            }
            else
            {
                if(st.empty())
                {
                    st.push('B');
                }
                else
                {
                    st.pop();
            
                }
        
            }
        }
        cout<<st.size()<<endl;
    }
    return 0;
}