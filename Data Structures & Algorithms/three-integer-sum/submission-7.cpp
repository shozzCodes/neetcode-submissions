class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        vector<vector<int>>res;
        sort(nums.begin(), nums.end());
        for(int k = 0; k < nums.size()-2; k++){
            if(k>0 && nums[k] == nums[k-1])
                continue;
            int i = k+1;
            int j = nums.size()-1;
            int tar = -nums[k];
            while(i<j){
                int tsum = nums[i] + nums[j];
                if(tsum == tar){
                    res.push_back({nums[k],nums[i],nums[j]});
                    i++;
                    j--;
                    while(i<j && nums[i] == nums[i-1]){
                        i++;
                    }
                    while(i<j && nums[j] == nums[j+1]){
                        j--;
                    }
                }else if(tsum < tar){
                    i++;
                }else{
                    j--;
                }
            }
        }
        return res;
    }
};
