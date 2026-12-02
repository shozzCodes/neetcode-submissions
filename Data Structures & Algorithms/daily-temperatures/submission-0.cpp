class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {
        vector<int>res;
        for(int i = 0; i < temperatures.size(); i++){
            int days = 0;
            for(int j = i+1; j < temperatures.size(); j++){
                if(temperatures[i] < temperatures[j]){
                    days = j;
                    break;
                }
            }
            if(days == 0){res.push_back(0);continue;}
            res.push_back(days - i);
        }
        return res;
    }
};
