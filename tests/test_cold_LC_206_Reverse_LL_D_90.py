from Closed_Book.cold_LC_206_Reverse_LL_D_90 import Cold_LC_206_RLL_D_90
from Topics_Learning.Linked_List.list_node import ListNode


def as_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


def test_reverse_linked_list() -> None:
    l1 = ListNode(1)
    l2 = ListNode(2)
    l3 = ListNode(3)
    l1.next = l2
    l2.next = l3
    rll = Cold_LC_206_RLL_D_90()
    assert as_list(rll.revLi(head=l1)) == [3, 2, 1]
    assert as_list(rll.revLi(head=None)) == []
    assert as_list(rll.revLi(head=ListNode(1))) == [1]
