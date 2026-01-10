#
# @lc app=leetcode.cn id=1658 lang=python
#
# [1658] 将 x 减到 0 的最小操作数
#

# @lc code=start
class Solution(object):
    def minOperations(self, nums, x):
        """
        :type nums: List[int]
        :type x: int
        :rtype: int
        """
        # 使用target可以很大程度上简化代码
        total_sum = sum(nums)
        target = total_sum - x
        n = len(nums)
        # 全部移除都不够，无解
        if target<0:
            return -1
        # 正好等于全部移除
        if target == 0:
            return n
        
        left = 0
        ans = -1
        s1 = 0
        #  改成滑动窗口， 滑动窗口内的值 + x = s, 找最长字串
        for right in range(0, n):
            s1 += nums[right]
            while s1 >= target:
                if s1 == target:
                    ans = max(ans, right - left + 1)
                s1 -= nums[left]
                left += 1

        return n-ans if ans!=-1 else ans 


# @lc code=end
