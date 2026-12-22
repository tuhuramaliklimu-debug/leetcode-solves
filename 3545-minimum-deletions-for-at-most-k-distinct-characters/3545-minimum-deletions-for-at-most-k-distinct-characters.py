class Solution(object):
    def minDeletion(self, s, k):
        count = sorted(Counter(s).values(),reverse=True)
        return sum(count[k:])
        