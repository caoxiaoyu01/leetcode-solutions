#
# @lc app=leetcode.cn id=209 lang=python
#
# [209] 长度最小的子数组
#

# @lc code=start
class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        left = 0
        ans = n+1
        s = 0
        # for循环用于移动滑动窗口的右侧
        for right in range(0, n):
            s+= nums[right]
            # while 固定住右边扔掉左边
            # 都是正数，左边一旦大于target,这个左端已经可以得出最短子数组
            # 单调性
            while s >= target:
                ans = min(ans, right-left+1)
                s-= nums[left]
                left+=1
        return 0 if ans == n+1 else ans

# 时间复杂度：O(n)
# 每个元素最多被访问2次，左右指针分别一次，left不会倒退
# 想不清楚的时候可以先不看循环，单纯看元素被访问次数
# @lc code=end

