#
# @lc app=leetcode.cn id=154 lang=python3
#
# [154] 寻找旋转排序数组中的最小值 II
#

# @lc code=start
class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        # 左闭右闭
        while left < right:
            mid = (left+right)//2
            if nums[mid] > nums[right]:
                left = mid+1
            elif nums[mid] < nums[right]:
                right = mid
            else: # nums[mid] == nums[-1]
                right -=1
        return nums[left]

# 时间复杂度：O(n) 最坏情况所有元素都一样 不停地从尾端扔掉元素
# @lc code=end
