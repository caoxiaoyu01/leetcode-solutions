#
# @lc app=leetcode.cn id=237 lang=python3
#
# [237] 删除链表中的节点
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def deleteNode(self, node):
        """
        :type node: ListNode
        :rtype: void Do not return anything, modify node in-place instead.
        """
        # 这里不知道node的上一个节点是谁 所以只能往后找
        node.val = node.next.val
        # C++ 需要手动回收跳过的节点
        node.next = node.next.next 
        
# @lc code=end

