class Node:
    def __init__(self, data):
        self.data = data
        self.next = self.prev = None

    def is_triangle(self):
        return self.next.next.next == self

#
# Wrapper class for double linked list
#
class Cycle:
    def __init__(self, head, nodes=None):
        self.head = head
        if nodes is None:
            nodes = {}
            current = head
            while True:
                nodes[current.data] = current
                current = current.next
                if current == head:
                    break
        self.nodes = nodes

    def __contains__(self, v):
        return v in self.nodes

    def __len__(self):
        return len(self.nodes)

    def replace(self, replace_v, new_head):
        node = self.nodes[replace_v]
        self.head = replace_node_with_list(node, new_head)

        current = new_head
        while True:
            self.nodes[current.data] = current
            current = current.next
            if current == new_head:
                break
            
        del self.nodes[replace_v]

    def split(self, chord):
        v1, v2 = chord
        node1 = self.nodes[v1]
        node2 = self.nodes[v2]
        head1, head2 = split_cycle(node1, node2)
        return Cycle(head1), Cycle(head2)

        # can do something smarter here by finding smallest cycle and updating nodes


def list2cycle(list):
    head = None
    for v in list:
        head = insert_at_end(head, v)
    return Cycle(head)


def display(head):
    current = head
    while True:
        print(current.data, end=" ")
        current = current.next
        if current == head:
            break
    print()

def insert_at_end(head, data):
    new_node = Node(data)

    if head is None:
        new_node.next = new_node.prev = new_node
        head = new_node
    else:
        new_node.next = head
        new_node.prev = head.prev
        head.prev.next = new_node
        head.prev = new_node
    
    return head


def replace_node_with_list(node, new_head):
    new_head.prev = node.prev

    current = new_head
    while current.next != new_head:
        current = current.next

    current.next = node.next
    node.next.prev = current

    node.prev.next = new_head

    return new_head.prev

def split_cycle(a, b):
    a2, b2 = Node(a.data), Node(b.data)

    b.prev.next = b2
    b2.prev = b.prev
    b2.next = a2

    a2.prev = b2
    a2.next = a.next
    a.next.prev = a2

    a.next = b
    b.prev = a

    return a, b2
