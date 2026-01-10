#
# @lc app=leetcode.cn id=92 lang=python3
#
# [92] 反转链表 II
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        # head -> pre
        # left -> cur

        # 加一个假的头，避免出现left就是第一个
        dummy = ListNode(next=head)
        p0 = dummy
        # dummy走到left上一个
        for _ in range(left - 1):
            p0 = p0.next

        pre = p0
        cur = p0.next
        for _ in range(right-left+1):
            nxt = cur.next
            cur.next = pre
            pre = cur
            cur = nxt

        # left -> cur p0.next是2，让2.next指向5
        p0.next.next = cur
        # head -> pre p0.next指向pre
        p0.next = pre

        return dummy.next

# 时间复杂度：O(right)

# @lc code=end
