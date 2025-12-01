from collections import Counter

# @lc app=leetcode.cn id=3 lang=python
#
# [3] 无重复字符的最长子串
#

# @lc code=start


class Solution(object):
    def lengthOfLongestSubstring(self, s):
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
            # 大于1说明 以当前这个左指针的最大长度到头了
            while cnt[s[right]] > 1:
                cnt[s[left]] -= 1
                left += 1
            # 右指针在右移的时候不断更新ans
            ans = max(ans, right - left + 1)
        return ans


# @lc code=end
