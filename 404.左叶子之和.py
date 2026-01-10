#
# @lc app=leetcode.cn id=404 lang=python3
#
# [404] 左叶子之和
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        ans = self.sumOfLeftLeaves(root.left)+self.sumOfLeftLeaves(root.right)
        # 叶子节点
        # 如果当前节点的左儿子是叶子，即左儿子的左右儿子均为空，
        # 那么把左儿子的节点值加到答案中
        left = root.left
        if left and left.left is None and left.right is None:
            ans += left.val

        return ans
# @lc code=end
