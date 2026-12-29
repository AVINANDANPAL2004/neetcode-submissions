from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        group=Counter(nums)
        return [nums for nums,freq in group.most_common(k)]

        