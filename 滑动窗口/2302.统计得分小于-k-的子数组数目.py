#
# @lc app=leetcode.cn id=2302 lang=python
#
# [2302] 统计得分小于 K 的子数组数目
#

# @lc code=start
class Solution(object):
    def countSubarrays(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        ans = 0
        n = len(nums)
        left = 0
        s = 0
        for right in range(0, n):
            s += nums[right]
            while s*(right - left + 1) >= k:
                s -= nums[left]
                left += 1
            ans += right - left + 1
        return ans
# @lc code=end
