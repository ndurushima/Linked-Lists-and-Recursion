from linked_list import LinkedList


class Node:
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



if __name__ == "__main__":
    """
    Use this file to create a LinkedList instance and perform operations 
    like insertion, recursion-based sum, search, and reverse.
    """

    # TODO: 1) Create a LinkedList instance
    

    # TODO: 2) Insert some sample data using insert_at_front or insert_at_end
    
    # TODO: 3) Display the list to verify insertion
    

    # TODO: 4) Call recursive_sum and print the result
    

    # TODO: 5) Call recursive_search with a target and print result
    

    # TODO: 6) Call recursive_reverse, then display the reversed list
    


# 