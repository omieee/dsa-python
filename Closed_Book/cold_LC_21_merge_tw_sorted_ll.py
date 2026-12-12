"""
Approach: so will create a dummy ll node assign it to current
will run a loo till either of list1 or list2 is not empty
and then check the calues of both the list if l1 is less then l2's val
current.next will point to that that l1 else to l2 and then within each if else will
increment either l1 or l2 to their respective next

at last when we get out of the loop will see if any list is still pending if true will
just append those ... anyways those will be sorted and will return dummy

Complexity:
T: O(n)
S: O(1)
"""

from Topics_Learning.Linked_List import ListNode


class Cold_LC_21_merge_two_sortedll_D21_D90:
    def cl21d90(
        self, list1: ListNode | None, list2: ListNode | None
    ) -> ListNode | None:
        dummy = ListNode()
        curr = dummy
        while list1 and list2:
            if list1.val < list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next

        if list1:
            curr.next = list1
        elif list2:
            curr.next = list2
        return dummy.next
