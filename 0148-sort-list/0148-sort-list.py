
class Solution(object):
    def sortList(self, head):

        # Base condition
        if not head or not head.next:
            return head

        # Find middle using slow and fast pointers
        slow = head
        fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        # Break linked list into two halves
        prev.next = None

        # Recursively sort both halves
        left = self.sortList(head)
        right = self.sortList(slow)

        # Merge both sorted halves
        return self.merge(left, right)

    def merge(self, left, right):

        dummy = ListNode(0)
        current = dummy

        while left and right:

            if left.val <= right.val:
                current.next = left
                left = left.next
            else:
                current.next = right
                right = right.next

            current = current.next

        # Attach remaining nodes
        if left:
            current.next = left
        else:
            current.next = right

        return dummy.next
