class Solution {
public:
    bool searchInRow(vector<vector<int>>& matrix, int row, int target){
        int low = 0;
        int high = matrix[0].size()-1;
        while(low<=high){
            int mid = low + (high - low)/2;
            if(matrix[row][mid] == target){
                return true;
            }else if(matrix[row][mid] > target){
                high = mid - 1;
            }else{
                low = mid + 1;
            }
        }
        return false;
    }
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int m = matrix.size();//rows
        int n = matrix[0].size();//cols

        int low = 0;
        int high = m-1;
        while(low<=high){
            int mid = low + (high - low)/2;
            if(matrix[mid][n-1] == target){
                return true;
            }else if(matrix[mid][n-1] < target){
                low = mid + 1;
            }else{
                high = mid - 1;
            }
        }
        if(low>=m)
            return false;
        int row_no = low;
        return searchInRow(matrix,row_no,target);
    }
};
