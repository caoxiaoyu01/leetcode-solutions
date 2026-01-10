#
# @lc app=leetcode.cn id=234 lang=python3
#
# [234] 回文链表
#
# from typing import Optional

# @lc code=start
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    # 找中间节点
    def midNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    # 反转链表
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        pre = None
        cur = head
        while cur:
            nxt = cur.next
            cur.next = pre
            pre = cur
            cur = nxt
        return pre

    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        # 从中间拆成两段 再反转比较
        mid = self.midNode(head)
        head2 = self.reverseList(mid)

        while head2:
            if head.val != head2.val:
                return False
            head =head.next
            head2 = head2.next
        return True

# @lc code=end

# def build_list(arr):
#     dummy = ListNode()
#     cur = dummy
#     for x in arr:
#         cur.next = ListNode(x)
#         cur = cur.next
#     return dummy.next

# def printList(node, name=""):
#     print(name, end=": ")
#     while node:
#         print(node.val, end=" -> ")
#         node = node.next
#     print("None")

# if __name__ == "__main__":
#     head = build_list([1,2,3,2,1])
#     s = Solution()
#     print("isPalindrome:", s.isPalindrome(head))







