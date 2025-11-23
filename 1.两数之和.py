#
# @lc app=leetcode.cn id=1 lang=python
#
# [1] 两数之和
#

# @lc code=start
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        # 灵神两数之和方法 先排序
        nums = nums.sort()
        left = 0
        right = len(nums) - 1
        while left < right:
            sum = nums[left]+nums[right]
            if sum == target:
                break
            elif sum < target:
                left += 1
            else:
                right -= 1

        return [left, right]

# @lc code=end
