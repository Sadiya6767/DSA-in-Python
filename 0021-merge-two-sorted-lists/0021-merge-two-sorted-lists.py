
class Solution(object):
    def mergeTwoLists(self, list1, list2):

        # Dummy node to simplify merging
        dummy = ListNode(0)
        current = dummy

        # Compare nodes until one list becomes empty
        while list1 and list2:

            if list1.val <= list2.val:
                current.next = list1  # Attach smaller node
                list1 = list1.next   # Move list1 pointer

            else:
                current.next = list2  # Attach smaller node
                list2 = list2.next   # Move list2 pointer

            current = current.next   # Move merged list pointer

        # Attach all remaining nodes
        current.next = list1 if list1 else list2

        # Return merged list (skip dummy node)
        return dummy.next
