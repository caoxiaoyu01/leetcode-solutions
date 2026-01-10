#
# @lc app=leetcode.cn id=1669 lang=python3
#
# [1669] 合并两个链表
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        # 1. 找到 a-1 节点
        preA = list1
        for _ in range(a - 1):
            preA = preA.next

        # 2. 找到 b 节点
        postB = preA
        for _ in range(b - a + 2):
            postB = postB.next

        # 3. 找到 list2 尾节点
        tail2 = list2
        while tail2.next:
            tail2 = tail2.next

        # 4. 执行替换
        preA.next = list2
        tail2.next = postB

        return list1


# @lc code=end
