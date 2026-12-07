class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        heap = []

        for number, frequency in count.items():
            heapq.heappush(heap, (frequency, number))
        
        res = []
        
        while len(heap) > k:
            heapq.heappop(heap)
        
        for i in range(k):
            freq, num = heapq.heappop(heap)
            res.append(num)
        return res

