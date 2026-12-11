from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = Counter(nums)
        l = d.most_common(k)
        return [l[i][0] for i in range(len(l))]