class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        #each task take 1 unit of time and we should do the most number one first

        jobs = {}
        for task in tasks:
            jobs[task] = 1 + jobs.get(task, 0)
        
        maxHeap = []
        for task, count in jobs.items():
            heapq.heappush(maxHeap, -1 * count) # -count, task
        
        q = deque() # -count, idle time
        time = 0

        while maxHeap or q:
            time += 1

            if maxHeap:
                count = 1 + heapq.heappop(maxHeap)
                if count:
                    q.append([count, time + n])
            
        
            #pop from queue and push back to maxHeap if time
            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        
        return time
