#
# @lc app=leetcode.cn id=34 lang=python3
#
# [34] 在排序数组中查找元素的第一个和最后一个位置
#

# @lc code=start
class Solution:
    # 左闭右开
    # def lower_bound_lr(self, nums, target):
    #     l, r = 0, len(nums)
    #     while l < r:
    #         mid = (l+r)//2
    #         if nums[mid] >= target:
    #             r = mid
    #         else:  # nums[mid] < target
    #             l = mid + 1
    #     # l==r 返回left
    #     return l
    def lower_bound_lr(self, nums, target):
        l, r = 0, len(nums)-1
        while l <= r:
            mid = (l+r)//2
            if nums[mid] >= target:
                r = mid - 1
            else:  # nums[mid]<target
                l = mid+1
        return l

    def searchRange(self, nums: List[int], target: int) -> List[int]:
        start = self.lower_bound_lr(nums, target)
        # len(nums) == 0 是错的，[2,2] 3 这个例子 l = 2 数组会越界
        # start == len(nums)防止数组越界，同时也包括了数组为空的情况
        if start == len(nums) or nums[start] != target:
            return [-1, -1]
        # start存在 end必定存在 找到target+1的位置 -1
        end = self.lower_bound_lr(nums, target+1)-1

        return [start, end]

 # @lc code=end
