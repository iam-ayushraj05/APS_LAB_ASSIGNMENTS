class BinaryTreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

    def __repr__(self):
        return str(self.value)


def build_sample_tree():
    return BinaryTreeNode(4,
        BinaryTreeNode(2, BinaryTreeNode(1), BinaryTreeNode(3)),
        BinaryTreeNode(6, BinaryTreeNode(5), BinaryTreeNode(7)))

from collections import deque

def count_nodes(node):
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)

def is_full(node):
    if node is None:
        return True
    if (node.left is None) != (node.right is None):
        return False
    return is_full(node.left) and is_full(node.right)

def is_perfect(node):
    h = get_height(node)
    n = count_nodes(node)
    return n == (2 ** h) - 1

def get_height(node):
    if node is None:
        return 0
    return 1 + max(get_height(node.left), get_height(node.right))

def is_complete(node):
    if node is None:
        return True
    queue = deque([node])
    found_non_full = False
    while queue:
        current = queue.popleft()
        if current.left:
            if found_non_full:
                return False
            queue.append(current.left)
        else:
            found_non_full = True
        if current.right:
            if found_non_full:
                return False
            queue.append(current.right)
        else:
            found_non_full = True
    return True


if __name__ == "__main__":
    tree = build_sample_tree()
    print("Nodes:", count_nodes(tree))
    print("Is full:", is_full(tree))
    print("Is perfect:", is_perfect(tree))
    print("Is complete:", is_complete(tree))
