from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       occur=Counter(nums)
       heap=[]
       for key in occur:
            heapq.heappush(heap,(occur[key],key))
            if len(heap)>k:
                heapq.heappop(heap)

        
       return[num[1] for num in heap]
