from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1
        print(nums, target)

        while l <= r:
            mid = (l+r) // 2
            left, right = nums[l], nums[r]
            mid_val = nums[mid]
            print(l, r, mid)
            if mid_val == target:
                return mid
            elif target == left:
                return l
            elif target == right:
                return r
            else:
                if target > left and target < right:
                    print('T1')
                    if target > mid_val:
                        print('T1 P1')
                        l = mid + 1
                    else:
                        print('T1 P1')
                        r = mid - 1
                elif target < left and target < right:
                    print('T2')
                    if mid_val > right:
                        if target < mid_val:
                            l = mid + 1
                        else:
                            r = mid - 1
                    else:
                        if target < mid_val:
                            r = mid - 1
                        else:
                            l = mid + 1


                elif target > left and target > right:
                    print('T3')
                    if mid_val > right:
                        if target < mid_val:
                            r = mid - 1
                        else:
                            l = mid + 1
                    else: # mid_val < right
                        if target < mid_val:
                            l = mid + 1
                        else:
                            r = mid - 1
                        
                elif target < left and target > right:
                    print('T4')
                    return -1
        else:
            return -1
                    