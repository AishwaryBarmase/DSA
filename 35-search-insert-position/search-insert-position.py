class Solution:
    
    def lowerbound(self, nums, target):
        n = len(nums)
        left = 0
        right = n - 1
        ans = n

        while left <= right:
            mid = (left + right) //2

            if nums[mid] >= target:
                ans = mid
                right = mid -1
            else:
                left = mid +1
        return ans

    def searchInsert(self, nums: list[int], target: int) -> int:
        return self.lowerbound(nums, target)
         