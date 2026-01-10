#
# @lc app=leetcode.cn id=1991 lang=python
#
# [1991] 找到数组的中间位置
#

# @lc code=start
# class Solution(object):
#     def findMiddleIndex(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: int
#         """
#         s = sum(nums)
#         nums_len = len(nums)
#         sum1 = 0
#         for i in range(0, nums_len):
#             # 调整累加在后面，可以避免 i=0 时 sum1 多加了 nums[0]
#             sum2 = s - sum1 - nums[i]
#             if sum1 == sum2:
#                 return i
#             sum1 += nums[i]
#         return -1


# 灵神方法：2left = total - nums[i]
class Solution(object):
    def findMiddleIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s = sum(nums)
        nums_len = len(nums)
        lefts = 0
        for i in range(0, nums_len):
            if 2*lefts == s - nums[i]:
                return i
            lefts += nums[i]
        return -1
    
# 时间复杂度: O(n)
# 空间复杂度: O(1)
# @lc code=end
