class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {
        vector<int>res(temperatures.size(), 0);
        stack<int>monotonicStack;
        for(int i = temperatures.size() - 1; i >= 0; i--){
            while(!monotonicStack.empty() && temperatures[monotonicStack.top()] <= temperatures[i]){
                monotonicStack.pop();
            }
            if(monotonicStack.empty()){
                monotonicStack.push(i);
                continue;
            }
            res[i] = monotonicStack.top() - i;
            monotonicStack.push(i);
        }
        return res;   
    }
};
