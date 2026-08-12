class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def create_linked_list():
    elements = list(map(int, input("Enter the elements of the linked list (space-separated): ").split()))
    if not elements:
        return None

    head = Node(elements[0])
    current = head
    for data in elements[1:]:
        current.next = Node(data)
        current = current.next
    return head

def reverse_linked_list(head):
    prev = None
    current = head

    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    return prev

def print_list(head):
    while head:
        print(head.data, end=" -> ")
        head = head.next
    print("None")

# Main code
head = create_linked_list()
print("Original Linked List:")
print_list(head)

reversed_head = reverse_linked_list(head)
print("Reversed Linked List:")
print_list(reversed_head)
