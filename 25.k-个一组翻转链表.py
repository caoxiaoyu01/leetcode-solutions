#
# @lc app=leetcode.cn id=25 lang=python3
#
# [25] K 个一组翻转链表
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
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
        while n >= k:
            n -= k
            for _ in range(k):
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

# 时间复杂度：O(n)

# @lc code=end
