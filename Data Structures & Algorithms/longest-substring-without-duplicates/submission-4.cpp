class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        unordered_set<char>hs;
        int res = 0;
        int l = 0;
        for(int r = 0; r < s.size(); r++){
            if(hs.count(s[r])){
                while(hs.count(s[r])){
                    hs.erase(s[l]);
                    l++;
                }
                hs.insert(s[r]);
            }else{
                hs.insert(s[r]);
                res = max(res, r-l+1);
            }
        }
        return res;
    }
};
