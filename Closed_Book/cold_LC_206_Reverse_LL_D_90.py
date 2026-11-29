from Topics_Learning.Linked_List.list_node import ListNode


"""
Approach: Will start with two variables previopus and current where previous
points to None and curr to heal .. and will loop through till current is there
and use a third variable to swap varibales by first 

Space = O(1)
Time = O(n)
"""


class Cold_LC_206_RLL_D_90:
    def revLi(self, head: ListNode | None) -> ListNode | None:
        pr = None
        curr = head

        while curr:
            nxt = curr.next
            curr.next = pr
            pr = curr
            curr = nxt
        return pr
