class node:
    def __init__(self, value):
        self.data = value
        self.next = None


class stack:
    def __init__(self):
        self.top = None

    def isempyt(self):
        return self.top is None

    def push(self, new_node):
        new_node.next = self.top
        self.top = new_node


class queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def isempty(self):
        return self.front is None

    # Enqueue: add a node at the rear
    def enqueue(self, new_node):
        if self.isempty():
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    # Dequeue: remove a node from the front
    def dequeue(self):
        if self.isempty():
            print("Queue is empty")
        else:
            temp = self.front
            print("Dequeued Element : ", temp.data)
            self.front = self.front.next
            if self.front is None:
                self.rear = None

    # Display from front to rear
    def print(self):
        if self.isempty():
            print("Queue is Empty")
        else:
            print("Queue contains :- ")
            temp = self.front
            while temp:
                print(temp.data)
                temp = temp.next

    # Reverse the queue using a stack
    def reverse_queue(self):
        s = stack()

        # step 1: move every node from the queue onto the stack
        while not self.isempty():
            temp = self.front
            self.front = self.front.next
            temp.next = None
            s.push(temp)
        self.rear = None

        # step 2: pop every node from the stack back into the queue
        while not s.isempyt():
            temp = s.top
            s.top = s.top.next
            temp.next = None
            self.enqueue(temp)

    # Merge another queue into this one (other's nodes go after this queue's rear)
    def merge_queue(self, other):
        if other.isempty():
            return
        if self.isempty():
            self.front = other.front
        else:
            self.rear.next = other.front
        self.rear = other.rear

        # the other queue's nodes now belong to this queue
        other.front = None
        other.rear = None

    # Check if this queue is identical to another queue
    def is_identical(self, other):
        a = self.front
        b = other.front

        while a and b:
            if a.data != b.data:
                return False
            a = a.next
            b = b.next

        # identical only if both queues ended at the same time
        return a is None and b is None


q = queue()
q.enqueue(node(10))
q.enqueue(node(20))
q.enqueue(node(30))
q.enqueue(node(40))
q.enqueue(node(50))
q.print()
q.dequeue()
q.print()

# Reverse the queue using a stack
q.reverse_queue()
print("After reversing:")
q.print()

# Merge two queues into one
q1 = queue()
q1.enqueue(node(1))
q1.enqueue(node(2))
q1.enqueue(node(3))

q2 = queue()
q2.enqueue(node(4))
q2.enqueue(node(5))
q2.enqueue(node(6))

print("\nQueue 1:")
q1.print()
print("Queue 2:")
q2.print()

q1.merge_queue(q2)
print("After merging queue 2 into queue 1:")
q1.print()
print("Queue 2 after merge:")
q2.print()

# Check if two queues are identical
a = queue()
b = queue()
c = queue()
d = queue()

for v in (10, 20, 30):
    a.enqueue(node(v))
    b.enqueue(node(v))

for v in (10, 20, 40):
    c.enqueue(node(v))

for v in (10, 20):
    d.enqueue(node(v))

print("\nQueue a:")
a.print()
print("Queue b:")
b.print()
print("a and b identical?", a.is_identical(b))

print("Queue c:")
c.print()
print("a and c identical?", a.is_identical(c))

print("Queue d:")
d.print()
print("a and d identical?", a.is_identical(d))

print("Two empty queues identical?", queue().is_identical(queue()))