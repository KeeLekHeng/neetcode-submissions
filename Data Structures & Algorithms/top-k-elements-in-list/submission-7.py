class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #frequency, number
        res = []
        heap = []
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        for value, frequency in count.items():
            heapq.heappush(heap, [frequency, value])

            if len(heap) > k:
                heapq.heappop(heap)

        for freq, val in heap:
            res.append(val)
        return res
