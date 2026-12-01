class Solution {
public:
    int removeElement(vector<int>& n, int val) {
        int k=0;
        for(int i=0 ; i<n.size();i++){
            if(n[i]!=val){
                n[k]=n[i];
                k++;
            }
        }
        return k;
    }
};