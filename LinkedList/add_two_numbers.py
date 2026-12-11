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

    def add_two_numbers(self, head1: Optional[Node], head2: Optional[Node])->Optional[Node]:
        t1=head1
        t2=head2
        carry=0

        dummyNode=Node(0)
        curr=dummyNode
        while t1 is not None or t2 is not None or carry>0:
            sum=carry
            if t1 is not None:
                sum+=t1.data
                t1=t1.next
            if t2 is not None:
                sum+=t2.data
                t2=t2.next

            newNode=Node(sum%10)
            carry=sum//10
            curr.next=newNode
            curr=curr.next

        return dummyNode.next


def main() -> None:
    num1 = [4, 8, 6]
    num2 = [2, 4, 8]
    linked_list = LinkedList()

    # Create a linked list from the given values
    head1 = linked_list.create_linked_list(num1)
    head2 = linked_list.create_linked_list(num2)

    # Print the linked list
    linked_list.print_linked_list(head1)
    print()
    linked_list.print_linked_list(head2)

    ansHead=linked_list.add_two_numbers(head1,head2)
    print(f'\nResult: ')
    linked_list.print_linked_list(ansHead)

if __name__=='__main__':
    main()