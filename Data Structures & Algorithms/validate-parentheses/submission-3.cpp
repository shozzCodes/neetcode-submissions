class Solution {
public:
    bool isValid(string s) {
        stack<char>str;
        for(char x : s){
            if(x == '[' || x == '{' || x == '('){
                str.push(x);
            }else if (str.empty()){
                return false;
            }else if(
                (str.top() == '[' && x == ']') || 
                (str.top() == '{' && x == '}') || 
                (str.top() == '(' && x == ')'))
            {
                str.pop();
            }else{
                return false;
            }
        }

        return str.empty();
    }
};