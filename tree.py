class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def createTree():
    val = int(input("Enter value (-1 for no node): "))

    if val == -1:
        return None

    node = Node(val)

    print(f"Enter LEFT child of {val}")
    node.left = createTree()

    print(f"Enter RIGHT child of {val}")
    node.right = createTree()

    return node

def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.value, end=" ")
    inorder(root.right)

def postorder(root):
    if root is None:
        return
    
    postorder(root.left)
    postorder(root.right)
    print(root.value,end=" ")

def search(root,target):
    if root is None:
        return
    
    curr=root
    while(curr!=None):
        if curr.value==target:
            return curr.value
        elif curr.value>target:
            curr=curr.left
        else:
            curr=curr.right

        


root = createTree()

print("\nInorder  (L Root R): ", end="")
inorder(root)

print("\nPostOrder (L R ROOT)",end=" ")
postorder(root)
print(" ")
print(search(root,11))