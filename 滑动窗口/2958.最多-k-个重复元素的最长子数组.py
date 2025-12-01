from collections import Counter
# @lc app=leetcode.cn id=2958 lang=python
#
# [2958] 最多 K 个重复元素的最长子数组
#

# @lc code=start


class Solution(object):
    def maxSubarrayLength(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        ans = 0
        left = 0
        cnt = Counter()  # hashmap char int
        for right in range(0, n):
            cnt[nums[right]] += 1
            while cnt[nums[right]] > k:
                cnt[nums[left]] -= 1
                left += 1
            ans = max(ans, right - left + 1)
        return ans


# @lc code=end
