class Solution(object):
    def mergeAlternately(self, word1, word2):
        res=""
        for a,b in zip(word1,word2):
            res+=a+b
        n=min(len(word1),len(word2))
        return res+word1[n:]+word2[n:]
    
        