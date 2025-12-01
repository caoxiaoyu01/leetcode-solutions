#
# @lc app=leetcode.cn id=713 lang=python
#
# [713] 乘积小于 K 的子数组
#

# @lc code=start
class Solution(object):
    def numSubarrayProductLessThanK(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        if k <= 1:
            return 0

        n = len(nums)
        ans = 0
        left = 0
        multi = 1
        # 右指针
        for right in range(0, n):
            multi *= nums[right]
            while multi >= k:
                # 得出当前左指针的小于k的子数组数量个数
                multi /= nums[left]
                left += 1
            # 计数一般在窗口合法的时候 不在while里面
            ans += (right - left + 1)
        return ans

# 时间复杂度:O(n) 每个元素最多被两个指针各访问一次

# @lc code=end
