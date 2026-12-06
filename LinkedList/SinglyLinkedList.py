from typing import Optional

class Node:

	def __init__(self, data: int, next: Optional['Node'] = None):
		# Store the value held by this node.
		self.data = data
        # Reference the next node; None indicates the end of the list.
		self.next = next

class LinkedList:

    def create_linked_list(self, values: list[int]) -> Optional[Node]:
        if not values:
            return None
        head = Node(values[0])
        temp = head

        for value in values[1:]:
            temp.next=Node(value)
            temp=temp.next

        return head

    def print_linked_list(self, head: Optional[Node]) -> None:
         temp=head
         while temp:
            print(temp.data, end=" -> ")
            temp=temp.next

    def length_of_linked_list(self, head: Optional[Node]) -> int:
        temp=head
        cnt=0
        while temp:
            temp=temp.next
            cnt+=1

        return cnt

    def search_in_linked_list(self, head: Optional[Node], key: int) -> bool:
        if head.data==key:
            return True
        
        temp=head
        while temp:
            if temp.data==key:
                return True
            temp=temp.next

        return False

    def delete_head_of_linked_list(self, head: Optional[Node]) -> Optional[Node]:
        if head is None:
            return head
        return head.next

    def delete_tail_of_linked_list(self, head: Optional[Node]) -> Optional[Node]:
        if head is None or head.next is None:
            return None
        
        temp=head
        while temp.next.next:
            temp=temp.next

        temp.next=None
        return head

    def delete_kth_element_of_linked_list(self, head: Optional[Node], k: int) -> Optional[Node]:
        if head is None:
            return head
        
        if k==1:
            return head.next
        
        temp=head
        prev=None
        cnt=1
        while temp and cnt!=k:
            prev=temp
            temp=temp.next
            cnt+=1
            

        if temp is not None and prev is not None:
            prev.next=temp.next

        return head

    def delete_element_with_value_X(self, head: Optional[Node], x: int) -> Optional[Node]:
        if head is None:
            return head
        
        if head.data==x:
            return head.next
        
        temp=head
        prev=None
        while temp and temp.data!=x:
            prev=temp
            temp=temp.next

        if temp is not None and prev is not None:
            prev.next=temp.next

        return head

    def insert_at_head_of_linked_list(self, head: Optional[Node], value: int) -> Node:
        new_node = Node(value)
        new_node.next = head
        return new_node

    def insert_at_tail_of_linked_list(self, head: Optional[Node], value: int) -> Node:
        new_node = Node(value)
        if head is None:
            return new_node
        
        temp=head
        while temp.next:
            temp=temp.next

        temp.next=new_node
        return head

    def insert_at_kth_position_of_linked_list(self, head: Optional[Node], k: int, value: int) -> Node:
        new_node = Node(value)
        if k == 1:
            new_node.next = head
            return new_node
        
        temp=head
        prev=None
        cnt=0
        while temp:
            cnt+=1
            if cnt==k:
                break
            prev=temp
            temp=temp.next

        prev.next=new_node
        new_node.next=temp

        return head

    def insert_before_value_X(self, head: Optional[Node], x: int, value: int) -> Node:
        new_node = Node(value)
        if head is None:
            return new_node
        
        if head.data==x:
            new_node.next=head
            return new_node
        
        temp=head
        prev=None
        while temp and temp.data!=x:
            prev=temp
            temp=temp.next

        if temp is not None and prev is not None:
            prev.next=new_node
            new_node.next=temp

        return head
      
def main() -> None:
    values = [4, 8, 6, 3, 2, 1, 5]
    linked_list = LinkedList()

    # Create a linked list from the given values
    head = linked_list.create_linked_list(values)

    # Print the linked list
    linked_list.print_linked_list(head)

    # Calculate and print the length of the linked list
    length = linked_list.length_of_linked_list(head)
    print(f"\nLength of the linked list: {length}")

    # Search for a value in the linked list
    key = 4
    found = linked_list.search_in_linked_list(head, key)
    if found:
        print(f"Value {key} found in the linked list.")
    else:
        print(f"Value {key} not found in the linked list.")

    # Delete the head of the linked list
    head = linked_list.delete_head_of_linked_list(head)
    print("Linked list after deleting the head:")
    linked_list.print_linked_list(head)

    # Delete the tail of the linked list
    head = linked_list.delete_tail_of_linked_list(head)
    print(f"\nLinked list after deleting the tail:")
    linked_list.print_linked_list(head)

    # Delete the k-th element of the linked list
    k = 5
    head = linked_list.delete_kth_element_of_linked_list(head, k)
    print(f"\nLinked list after deleting the {k}-th element:")
    linked_list.print_linked_list(head)

    # Delete an element with a specific value from the linked list
    x = 8
    head = linked_list.delete_element_with_value_X(head, x)
    print(f"\nLinked list after deleting the element with value {x}:")
    linked_list.print_linked_list(head)

    # Insert a new element at the head of the linked list
    new_value = 10
    head = linked_list.insert_at_head_of_linked_list(head, new_value)
    print(f"\nLinked list after inserting {new_value} at the head:")
    linked_list.print_linked_list(head)

    # Insert a new element at the tail of the linked list
    new_value = 20
    head = linked_list.insert_at_tail_of_linked_list(head, new_value)
    print(f"\nLinked list after inserting {new_value} at the tail:")
    linked_list.print_linked_list(head)

    # Insert a new element at the k-th position of the linked list
    k = 4
    value = 49
    head = linked_list.insert_at_kth_position_of_linked_list(head, k, value)
    print(f"\nLinked list after inserting {value} at the {k}-th position:")
    linked_list.print_linked_list(head)

    # Insert a new element before a specific value in the linked list
    x = 3
    value = 100
    head = linked_list.insert_before_value_X(head, x, value)
    print(f"\nLinked list after inserting {value} before the value {x}:")
    linked_list.print_linked_list(head)


if __name__ == "__main__":
    main()
