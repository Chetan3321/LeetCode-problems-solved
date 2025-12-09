# 1. Define ListNode
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# 2. Helper: Convert Python list to linked list
def build_list(values):
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next

# 3. Helper: Convert linked list to Python list
def to_list(node):
    output = []
    while node:
        output.append(node.val)
        node = node.next
    return output

# 4. Define Solution
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        carry = 0
        dummy = ListNode(0)
        curr = dummy

        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            total = v1 + v2 + carry
            carry = total // 10
            digit = total % 10

            curr.next = ListNode(digit)
            curr = curr.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next

# 5. Build linked lists from Python lists
l1 = build_list([2, 4, 3])
l2 = build_list([5, 6, 4])

# 6. Run solution
obj = Solution()
result_node = obj.addTwoNumbers(l1, l2)

# 7. Convert result to Python list for easy viewing
print(to_list(result_node))  # Output: [7, 0, 8]
