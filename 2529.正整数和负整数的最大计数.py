#
# @lc app=leetcode.cn id=2529 lang=python3
#
# [2529] 正整数和负整数的最大计数
#

# @lc code=start
class Solution:
    def lower_bound(self, nums, target):
        # 左闭右开区间写法
        l, r = 0, len(nums)
        while l < r:
            mid = (l+r)//2
            if nums[mid] >= target:
                r = mid
            else:  # nums < target
                l = mid + 1
        return l

    def maximumCount(self, nums: List[int]) -> int:
        # 相当于把0插入找位置 比大小
        left = self.lower_bound(nums, 0)
        right = self.lower_bound(nums, 1)
        # neg_nums = left, pos_nums= len(nums)-right
        ans = max(left, len(nums)-right)

        return ans

# @lc code=end
