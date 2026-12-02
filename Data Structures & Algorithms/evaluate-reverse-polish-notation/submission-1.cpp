class Solution {
public:
    int evalRPN(vector<string>& tokens) {
        stack<int>st;
        char oper = '+';
        for(string ch : tokens){
            if(isdigit(ch[0]) || ch[1]){
                st.push(stoi(ch));
            }else{
                oper = ch[0];
                int num1 = st.top();
                st.pop();
                int num2 = st.top();
                st.pop();
                if(oper == '+'){
                    st.push(num1 + num2);
                }else if(oper == '-'){
                    st.push(num2-num1);
                }else if(oper == '*'){
                    st.push(num1 * num2);
                }else if(oper == '/'){
                    st.push(num2 / num1);
                }
            }
        }
        
        return st.top();
    }
};
