class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(root, data):
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)
    else:
        root.right = insert(root.right, data)

    return root


# Non-recursive Level Order Traversal
def level_order(root):

    if root is None:
        print("Tree is empty")
        return

    queue = []
    front = 0
    level=1
    queue.append(root)

    while front < len(queue):
        
        count = len(queue) - front
        print("Level", level, ":", count, "nodes")
        for i in range(count):
            current = queue[front]
            front += 1

            print(current.data, end=" ")

            if current.left is not None:
                queue.append(current.left)

            if current.right is not None:
                queue.append(current.right)
        level+=1

# Main Program
root = None

elements = [50, 30, 70, 20, 40, 60, 80]

for value in elements:
    root = insert(root, value)

print("Level Order Traversal:")
level_order(root)