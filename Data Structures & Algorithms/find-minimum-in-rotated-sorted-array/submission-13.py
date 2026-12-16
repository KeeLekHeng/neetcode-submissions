class Solution:
    def findMin(self, nums: List[int]) -> int:
        minimum = nums[0]
        l, r = 0, len(nums) - 1

        while l <= r:
            middle = (l + r) // 2
            minimum = min(minimum, nums[middle])

            if nums[middle] >= nums[l]:
                minimum = min(nums[l], minimum)
                l = middle + 1
            else:
                r = middle - 1
        
        return minimum


        