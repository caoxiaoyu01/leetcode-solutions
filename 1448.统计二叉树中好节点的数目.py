#
# @lc app=leetcode.cn id=1448 lang=python3
#
# [1448] 统计二叉树中好节点的数目
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # def goodNodes(self, root: Optional[TreeNode]) -> int:
    # if root is None:
    #     return 0
    # cnt = 0
    # x = root.val

    # def dfs(node: Optional[TreeNode], x: int):
    #     nonlocal cnt
    #     if node.val >= x:
    #         cnt += 1
    #     x = max(node.val, x)
    #     if node.left:
    #         dfs(node.left, x)
    #     if node.right:
    #         dfs(node.right, x)
    # dfs(root, x)

    # return cnt

    # class Solution:
    def goodNodes(self, root: TreeNode, mx=-inf) -> int:
        if root is None:
            return 0
        left = self.goodNodes(root.left, max(mx, root.val))
        right = self.goodNodes(root.right, max(mx, root.val))
        return left + right + (mx <= root.val)
# @lc code=end
