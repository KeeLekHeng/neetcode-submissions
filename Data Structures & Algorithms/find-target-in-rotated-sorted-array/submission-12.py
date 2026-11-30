class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            middle = (l + r) // 2
            if nums[middle] == target:
                return middle

            #left sorted part
            if nums[middle] >= nums[l]:
                if nums[middle] < target or target < nums[l]:
                    l = middle + 1
                else:
                    r = middle - 1


            #right sorted part
            else:
                if target < nums[middle] or target > nums[r]:
                    r = middle - 1
                else:
                    l = middle + 1
            
        return -1



            
# 6 1 2 3 4 5