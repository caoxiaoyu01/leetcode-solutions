#
# @lc app=leetcode.cn id=2730 lang=python
#
# [2730] 找到最长的半重复子字符串
#

# @lc code=start
class Solution(object):
    def longestSemiRepetitiveSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        left = 0
        ans = 0
        last_repeat = -1
        if n == 1:
            return 1

        for right in range(1, n):
            if s[right] == s[right-1]:
                if last_repeat >-1:
                    # 左指针应该跳过上一次重复的地方，以第二次重复为准
                    left = last_repeat
                last_repeat = right
            ans = max(ans, right - left + 1)

        return ans
# @lc code=end
