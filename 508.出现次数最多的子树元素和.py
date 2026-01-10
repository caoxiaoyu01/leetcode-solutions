#
# @lc app=leetcode.cn id=508 lang=python3
#
# [508] 出现次数最多的子树元素和
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import defaultdict


class Solution:
    def findFrequentTreeSum(self, root: Optional[TreeNode]) -> List[int]:
        cnt = defaultdict(int)
        if root is None:
            return []

        def dfs(node):
            if node is None:
                return 0

            left_s = dfs(node.left)
            right_s = dfs(node.right)
            s = node.val + left_s + right_s
            cnt[s] += 1
            return s
        dfs(root)
        max_freq = max(cnt.values())
        ans = []
        # 或者写成 [s for s, f in cnt.items() if f == max_freq]
        for s,f in cnt.items():
            if f == max_freq:
                ans.append(s)
        return ans

# @lc code=end
