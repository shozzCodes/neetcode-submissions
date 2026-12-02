class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map<string, vector<string>>hashMap;
        for(string str : strs){
            string key = str;
            sort(key.begin(), key.end());
            hashMap[key].push_back(str);
        }
        vector<vector<string>>res;
        for(auto it : hashMap){
            res.push_back(it.second);
        }
        return res;
    }
};
