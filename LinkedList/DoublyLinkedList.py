from typing import Optional

class Node:

	def __init__(self, data: int, next: Optional['Node'] = None, prev: Optional['Node'] = None):
		# Store the value held by this node.
		self.data = data
        # Reference the next node; None indicates the end of the list.
		self.next = next
        # Reference the previous node; None indicates the start of the list.
		self.prev = prev

class DoublyLinkedList:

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

    def delete_head_of_doubly_linked_list(self, head: Optional[Node]) -> Optional[Node]:
        if head is None or head.next is None:
            return head
        
        new_head = head.next

        if new_head is not None:
            new_head.prev = None

        return new_head


    def delete_tail_of_doubly_linked_list(self, head: Optional[Node]) -> Optional[Node]:
        if head is None or head.next is None:
            return None

        temp=head
        while temp.next:
            temp=temp.next

        prev_node = temp.prev
        prev_node.next = None
        temp.prev = None

        return head

    def delete_kth_node_of_doubly_linked_list(self, head: Optional[Node], k: int) -> Optional[Node]:
        if head is None or k <= 0:
            return head

        if k == 1:
            prev_head = head
            head=head.next
            if head is not None:
                head.prev = None

            prev_head.next = None
            prev_head.prev = None

            return head

        temp=head
        cnt=0
        while temp:
            cnt+=1
            if cnt == k:
                break
            temp=temp.next

        prev_node = temp.prev
        next_node = temp.next
        prev_node.next = next_node
        if next_node is not None:
            next_node.prev = prev_node

        temp.prev = None
        temp.next = None

        return head

    def delete_given_node_of_doubly_linked_list(self, head: Optional[Node], node_to_delete: Node) -> Optional[Node]:
        if head is None or node_to_delete is None:
            return head

        temp=head
        while temp:
            if temp == node_to_delete:
                break
            temp=temp.next

        prev_node = temp.prev
        next_node = temp.next
        if prev_node is not None:
            prev_node.next = next_node
        else:
            head = next_node

        if next_node is not None:
            next_node.prev = prev_node

        temp.prev = None
        temp.next = None

        return head

    def insert_at_head_of_doubly_linked_list(self, head: Optional[Node], value: int) -> Node:
        new_node = Node(value, head, None)
        if head is not None:
            head.prev = new_node

        return new_node

    def insert_at_tail_of_doubly_linked_list(self, head: Optional[Node], value: int) -> Node:
        new_node = Node(value)
        if head is None:
            return new_node

        temp=head
        while temp.next:
            temp=temp.next

        temp.next=new_node
        new_node.prev=temp

        return head

    def insert_before_kth_node_of_doubly_linked_list(self, head: Optional[Node], k: int, value: int) -> Node:
        new_node = Node(value)

        if k==1:
            new_node.next=head
            if head is not None:
                head.prev=new_node
            return new_node

        temp=head
        cnt=0
        while temp:
            cnt+=1
            if cnt==k:
                break
            temp=temp.next

        prev_node = temp.prev
        prev_node.next=new_node
        new_node.prev=prev_node
        new_node.next=temp
        temp.prev=new_node       

        return head

    def insert_before_given_node_of_doubly_linked_list(self, head: Optional[Node], node_to_insert_before: Node, value: int) -> Node:
        new_node = Node(value)

        if head is None or node_to_insert_before is None:
            return head

        prev_node = node_to_insert_before.prev
        if prev_node is not None:
            prev_node.next=new_node
        new_node.prev=prev_node
        new_node.next=node_to_insert_before
        node_to_insert_before.prev=new_node

        return head

def main() -> None:
    values = [4, 8, 6, 3, 2, 12, 5]

    # Create a doubly linked list from the given values
    doubly_linked_list = DoublyLinkedList()
    head = doubly_linked_list.create_doubly_linked_list(values)

    # Print the doubly linked list
    print("Doubly linked list:")
    doubly_linked_list.print_doubly_linked_list(head)

    # Delete the head of the doubly linked list
    head = doubly_linked_list.delete_head_of_doubly_linked_list(head)
    print("\nDoubly linked list after deleting the head:")
    doubly_linked_list.print_doubly_linked_list(head)

    # Delete the tail of the doubly linked list
    head = doubly_linked_list.delete_tail_of_doubly_linked_list(head)
    print("\nDoubly linked list after deleting the tail:")
    doubly_linked_list.print_doubly_linked_list(head)

    # Delete the k-th node of the doubly linked list
    k = 3
    head = doubly_linked_list.delete_kth_node_of_doubly_linked_list(head, k)
    print(f"\nDoubly linked list after deleting the {k}-th node:")
    doubly_linked_list.print_doubly_linked_list(head)

    # Delete a given node of the doubly linked list
    node_to_delete = head.next.next.next    
    head = doubly_linked_list.delete_given_node_of_doubly_linked_list(head, node_to_delete)
    print("\nDoubly linked list after deleting a given node:")
    doubly_linked_list.print_doubly_linked_list(head)

    # Insert a new element at the head of the doubly linked list
    new_value = 100
    head = doubly_linked_list.insert_at_head_of_doubly_linked_list(head, new_value)
    print(f"\nDoubly linked list after inserting {new_value} at the head:")
    doubly_linked_list.print_doubly_linked_list(head)

    # Insert a new element at the tail of the doubly linked list
    new_value = 200
    head = doubly_linked_list.insert_at_tail_of_doubly_linked_list(head, new_value)
    print(f"\nDoubly linked list after inserting {new_value} at the tail:")
    doubly_linked_list.print_doubly_linked_list(head)

    # Insert a new element before the k-th node of the doubly linked list
    k = 3
    new_value = 150
    head = doubly_linked_list.insert_before_kth_node_of_doubly_linked_list(head, k, new_value)
    print(f"\nDoubly linked list after inserting {new_value} before the {k}-th node:")
    doubly_linked_list.print_doubly_linked_list(head)

    # Insert a new element before a given node of the doubly linked list
    node_to_insert_before = head.next
    new_value = 125
    head = doubly_linked_list.insert_before_given_node_of_doubly_linked_list(head, node_to_insert_before, new_value)
    print(f"\nDoubly linked list after inserting {new_value} before a given node:")
    doubly_linked_list.print_doubly_linked_list(head)


if __name__ == "__main__":
    main()