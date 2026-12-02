class Solution {
public:
    vector<int> getConcatenation(vector<int>& nums) {
        int a_size = nums.size();
        vector<int>ans(2*a_size);
        for (int i = 0; i < a_size; i++)
        {
            ans[i] = nums[i];
            ans[i+a_size] = nums[i];

        }
        return ans;
    }
};