from collections import Counter
# @lc app=leetcode.cn id=3090 lang=python
#
# [3090] 每个字符最多出现两次的最长子字符串
#

# @lc code=start


class Solution(object):
    def maximumLengthSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        ans = 0
        left = 0
        cnt = Counter()  # hashmap char int
        for right in range(0, n):
            cnt[s[right]] += 1
            while cnt[s[right]] > 2:
                cnt[s[left]] -= 1
                left += 1
            ans = max(ans, right - left+1)
        return ans

# @lc code=end
