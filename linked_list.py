
class Node:
    """
    A Node class to store integer data and a reference to the next node.
    """

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_at_front(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    

    def recursive_sum(self):
        def sum_nodes(node):
            if node is None:
                return 0
            return node.data + sum_nodes(node.next)
        
        return sum_nodes(self.head)
       

    def recursive_reverse(self):
        def reverse_nodes(prev, current):
            if current is None:
                return prev
            next_node = current.next
            current.next = prev
            return reverse_nodes(current, next_node)
        
        self.head = reverse_nodes(None, self.head)
        

    def recursive_search(self, target):
        def search_nodes(current):
            if current is None:
                return False
            if current.data == target:
                return True
            return search_nodes(current.next)
        
        return search_nodes(self.head)


    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
