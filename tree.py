from collections import deque   # used for level order traversal (BFS)

class Node:
    def __init__(self, value):
        self.value = value      # store node value
        self.left = None        # left child
        self.right = None       # right child


# --------- Tree Creation ----------
root = Node(1)                  # root node
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.right.left = Node(6)
root.right.right = Node(7)


# --------- Recursive Inorder (LNR) ----------
def inorder_print(root):
    if root is None:            # base case
        return
    inorder_print(root.left)    # visit left subtree
    print(root.value, end=" ")  # process root
    inorder_print(root.right)   # visit right subtree


# --------- Recursive Preorder (NLR) ----------
def preorder_print(root):
    if root is None:            # base case
        return
    print(root.value, end=" ")  # process root first
    preorder_print(root.left)   # left subtree
    preorder_print(root.right)  # right subtree


# --------- Recursive Postorder (LRN) ----------
def postorder_print(root):
    if root is None:            # base case
        return
    postorder_print(root.left)  # left subtree
    postorder_print(root.right) # right subtree
    print(root.value, end=" ")  # process root last


# --------- Level Order Traversal (BFS) ----------
def level_order(root):
    q = deque()                 # queue for BFS
    res = []                    # stores levels
    q.append(root)              # start with root

    while q:
        q_length = len(q)       # number of nodes at current level
        level = []              # current level values

        for i in range(q_length):
            node = q.popleft()  # dequeue node
            if node:
                level.append(node.value)  # add node value
                q.append(node.left)       # enqueue left child
                q.append(node.right)      # enqueue right child

        if level:
            res.append(level)   # append completed level

    return res                  # list of levels


# --------- Iterative Inorder Traversal ----------
def iterative_inorder(root):
    stk = []                    # stack to simulate recursion
    res = []                    # inorder result
    curr = root                 # start from root

    while curr or stk:          # continue until stack empty and curr None
        while curr:
            stk.append(curr)    # push node
            curr = curr.left   # go left

        curr = stk.pop()        # pop leftmost node
        res.append(curr.value)  # process node
        curr = curr.right       # move to right subtree

    return res


# --------- Maximum Depth / Height ----------
def max_depth(root):
    if root is None:            # empty tree height = 0
        return 0
    else:
        return 1 + max(         # 1 for current node
            max_depth(root.left),   # height of left subtree
            max_depth(root.right)   # height of right subtree
        )


# --------- Diameter of Binary Tree ----------
def diameterOfBinaryTree(root):
    diameter = 0                # stores maximum diameter (edges)

    def height(node):
        nonlocal diameter
        if not node:
            return 0            # height of empty tree

        left = height(node.left)    # left subtree height
        right = height(node.right)  # right subtree height

        diameter = max(diameter, left + right)  # update diameter

        return 1 + max(left, right) # return height

    height(root)                # start DFS
    return diameter             # final diameter


# --------- Output ----------
print(diameterOfBinaryTree(root))  # prints diameter of tree
