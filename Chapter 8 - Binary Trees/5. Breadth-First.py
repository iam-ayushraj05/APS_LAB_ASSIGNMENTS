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

def levelorder(start_node, action):
    if not start_node:
        return
    queue = deque([start_node])
    while queue:
        node = queue.popleft()
        action(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)


if __name__ == "__main__":
    tree = build_sample_tree()
    print("Level order:", end=" ")
    levelorder(tree, lambda n: print(n.value, end=" "))
    print()
