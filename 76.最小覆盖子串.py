from collections import Counter
# @lc app=leetcode.cn id=76 lang=python
#
# [76] 最小覆盖子串
#

# @lc code=start


class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """

        cnt_t = Counter(t)
        cnt_s = Counter()
        n = len(s)
        left = 0
        # 指针可以直接从数组中截取数字，保存左右指针
        ans_left = -1
        ans_right = n
        for right in range(0, n):
            cnt_s[s[right]] += 1
            while cnt_s >= cnt_t:
                if right - left < ans_right - ans_left:
                    ans_right = right
                    ans_left = left
                cnt_s[s[left]] -= 1
                left += 1

        return "" if ans_left < 0 else s[ans_left:ans_right+1]
# @lc code=end
