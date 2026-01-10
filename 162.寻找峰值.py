#
# @lc app=leetcode.cn id=162 lang=python3
#
# [162] 寻找峰值
#

# @lc code=start
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        # 左闭右开
        # left, right = 0, len(nums)
        # while left < right:
        #     mid = (left+right)//2
        #     # mid+1 一定要存在
        #     if (mid+1)<len(nums) and nums[mid] < nums[mid+1]:  # 峰值在右边
        #         left = mid +1
        #     else:
        #         right =mid

        # 左闭右闭
        left, right = 0, len(nums)-1
        while left < right:
            mid = (left+right)//2
            if nums[mid] < nums[mid+1]:
                left = mid+1
            else:
                right = mid
        return left
# @lc code=end
