from typing import Optional

class Node:

	def __init__(self, data: int, next: Optional['Node'] = None, prev: Optional['Node'] = None):
		# Store the value held by this node.
		self.data = data
        # Reference the next node; None indicates the end of the list.
		self.next = next
        # Reference the previous node; None indicates the start of the list.
		self.prev = prev

class Solution:
    def create_doubly_linked_list(self, values: list[int]) -> Optional[Node]:
        if not values:
            return None
        head = Node(values[0])
        temp = head
      
        for value in values[1:]:
            new_node = Node(value)
            temp.next = new_node
            new_node.prev =temp
            temp = temp.next
      
        return head
      
    def print_doubly_linked_list(self, head: Optional[Node]) -> None:
        temp=head
        while temp:
            print(temp.data, end=" <-> ")
            temp=temp.next
      
        
    def reverse_doubly_linked_list(self, head: Optional[Node]=None)->Optional[Node]:
        curr=head
        prev=None
        while curr:
            prev=curr.prev
            curr.prev=curr.next
            curr.next=prev
            curr=curr.prev

        return prev.prev
         
def main() -> None:
    values = [4, 8, 6, 3, 2, 12, 5]

    # Create a doubly linked list from the given values
    doubly_linked_list = Solution()
    head = doubly_linked_list.create_doubly_linked_list(values)

    # Print the doubly linked list
    print("Doubly linked list:")
    doubly_linked_list.print_doubly_linked_list(head)

    print('\nLinked List after Reversal:')
    # Reverse the DLL
    head = doubly_linked_list.reverse_doubly_linked_list(head)

    # Print the Reversed Linkedlist
    doubly_linked_list.print_doubly_linked_list(head)

if __name__ == "__main__":
    main()