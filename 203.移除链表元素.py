#
# @lc app=leetcode.cn id=203 lang=python3
#
# [203] 移除链表元素
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        cur = dummy
        # 这里cur.next = cur.next.next 永远安全 python语言特点有关 C++不行
        # 只要保证 cur.next 存在 就可以写cur.next = cur.next.next
        # 访问cur.next.next.val 或 cur.next.next.next 会越界
        while cur.next:
            if cur.next.val == val:
                cur.next = cur.next.next
            else:
                cur = cur.next
        return dummy.next
# @lc code=end
