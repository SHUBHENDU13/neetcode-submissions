class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countmap = {}
        for n in nums:
            countmap[n] = 1 + countmap.get(n, 0)
        
        heap = []
        for key in countmap:
            heapq.heappush(heap, [countmap[key], key])
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        
        return res