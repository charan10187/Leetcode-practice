class Solution {
    public int twoEggDrop(int n) {
        int drop = 0;
        while (drop*(drop+1)/2<n){
            drop++;
        } 
        return drop;
    }
}