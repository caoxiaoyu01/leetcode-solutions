#
# @lc app=leetcode.cn id=1004 lang=python
#
# [1004] 最大连续1的个数 III
#

# @lc code=start
class Solution(object):
    def longestOnes(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        ans = 0
        left = 0
        zero_count = 0
        for right in range(0, n):
            if nums[right] == 0:
                zero_count += 1
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1

            ans = max(ans, right - left + 1)
        return ans
# @lc code=end
