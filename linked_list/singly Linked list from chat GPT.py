
# Step 1: Create a Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Step 2: Create a Singly Linked List
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert a new node at the end
    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    # Insert a new node at the beginning
    def prepend(self, data):
        #crate object from above class
        new_node = Node(data)

        new_node.next = self.head
        #self head from above step 2 class method
        self.head = new_node

    # Delete a node by value
    def delete(self, data):
        if self.head is None:
            return

        if self.head.data == data:
            self.head = self.head.next
            return

        current = self.head

        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                return

            current = current.next

    # Search for a value
    def search(self, data):
        current = self.head

        while current is not None:
            if current.data == data:
                return True

            current = current.next

        return False

    # Display the linked list
    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


# Step 3: Test the Linked List
my_list = LinkedList()

my_list.append(10)
my_list.append(20)
my_list.append(30)

my_list.prepend(5)

my_list.display()

my_list.delete(20)
my_list.display()

print("Search 30:", my_list.search(30))
print("Search 100:", my_list.search(100))
