#
# @lc app=leetcode.cn id=129 lang=python3
#
# [129] 求根节点到叶节点数字之和
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        ans = 0

        def dfs(root: Optional[TreeNode], x: int):
            # dfs x=x⋅10+node.val
            if root is None:
                return 0
            x = x*10+root.val
            if root.left is None and root.right is None:
                nonlocal ans
                ans += x
                return
            dfs(root.left, x)
            dfs(root.right, x)
        dfs(root, 0)

        return ans


# @lc code=end
