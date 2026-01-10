#
# @lc app=leetcode.cn id=2962 lang=python
#
# [2962] 统计最大元素出现至少 K 次的子数组
#

# @lc code=start
class Solution(object):
    def countSubarrays(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        m = max(nums)
        left = 0
        m_count = 0
        ans = 0
        n = len(nums)
        for right in range(0, n):
            if nums[right] == m:
                m_count += 1
            while m_count == k:
                ans += n-right
                if nums[left] == m:
                    m_count -= 1
                left += 1
        return ans


# @lc code=end
