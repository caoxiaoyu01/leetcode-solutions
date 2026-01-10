#
# @lc app=leetcode.cn id=24 lang=python3
#
# [24] 两两交换链表中的节点
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 需要知道整个链表长度
        n = 0
        cur = head
        while cur:
            n += 1
            cur = cur.next

        dummy = ListNode(next=head)
        p0 = dummy

        pre = p0
        cur = p0.next
        while n >= 2:
            n -= 2
            for _ in range(2):
                nxt = cur.next
                cur.next = pre
                pre = cur
                cur = nxt

            nxt = p0.next
            # left -> cur p0.next是2，让2.next指向5
            p0.next.next = cur
            # head -> pre p0.next指向pre
            p0.next = pre
            # 每k个 p0都要站到反转后的尾节点
            p0 = nxt
        return dummy.next
# @lc code=end

