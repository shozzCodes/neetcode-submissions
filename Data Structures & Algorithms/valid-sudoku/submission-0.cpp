class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        unordered_set<char>rows[9];
        unordered_set<char>cols[9];
        unordered_set<char>box[9];
        for(int row = 0; row < 9; row++){
            for(int col = 0; col < 9; col++){
                char val = board[row][col];
                int box_i = (row / 3) * 3 + (col / 3);
                if(val == '.'){
                    continue;
                }
                if(rows[row].count(val) || cols[col].count(val) || box[box_i].count(val)){
                    return false;
                }
                rows[row].insert(val);
                cols[col].insert(val);
                box[box_i].insert(val);
            }
        }
        return true;
    }
};
