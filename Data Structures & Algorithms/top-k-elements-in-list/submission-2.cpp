class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int , int>hTable;
        for(int num : nums){
            hTable[num]++;
        }
        sort(nums.begin(), nums.end(), [&](int a , int b){return hTable[a] > hTable[b];});
        vector<int>res;
        unordered_set<int>used;
        for(int num : nums){
            if(!used.count(num)){
                res.push_back(num);
                used.insert(num);
            }
            if(res.size() == k){
                break;
            }
        }
        return res;
    }
};
