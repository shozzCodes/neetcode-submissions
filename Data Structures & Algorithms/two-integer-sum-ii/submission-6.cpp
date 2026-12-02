class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int f = 0;
        int s = numbers.size() - 1;
        while(f < s){
            int sum = numbers[f] + numbers[s];
            if(sum == target){
                return {f+1,s+1};
            }else if(sum > target){
                --s;
            }else if(sum < target){
                ++f;
            }
        }
        return {};
    }
};
