class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        min_nums = nums[0]
        while l <= r:
            mid = (l+r) // 2
            min_nums = min(min_nums, nums[mid])
            if nums[mid] <= nums[r]:
                r = mid - 1
            elif nums[mid] >= nums[r]:
                l = mid +1
        return min_nums