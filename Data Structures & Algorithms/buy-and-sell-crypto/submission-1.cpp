class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int profit = 0;
        // int sell = INT_MIN;
        int cost = INT_MAX;
        for(int i = 0; i < prices.size(); i++){
            cost = min(prices[i], cost);
            // sell = max(prices[i], sell);
            int cur_p = prices[i] - cost;
            if(cur_p<0){
                profit = 0;
                continue;
            }
            profit = max(cur_p, profit);
        }
        return profit;
    }
};
