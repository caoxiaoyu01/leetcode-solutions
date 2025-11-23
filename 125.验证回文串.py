#
# @lc app=leetcode.cn id=125 lang=python
#
# [125] 验证回文串
#

# @lc code=start
class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        n = len(s)
        left,right = 0, n-1
        # 注意这里需要连续地判断 elif（douz
        while left <= right:
            if not s[left].isalnum():
                left +=1
            elif not s[right].isalnum():
                right -=1
            elif s[left].lower() == s[right].lower():
                left +=1
                right -=1
            else: 
                return False
        return True

            
# @lc code=end

