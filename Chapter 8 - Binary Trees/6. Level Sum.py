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

def level_sum(start_node):
    if not start_node:
        return {}
    result = {}
    queue = deque([(start_node, 0)])
    while queue:
        node, level = queue.popleft()
        result[level] = result.get(level, 0) + node.value
        if node.left:
            queue.append((node.left, level + 1))
        if node.right:
            queue.append((node.right, level + 1))
    return result


if __name__ == "__main__":
    tree = BinaryTreeNode(4,
        BinaryTreeNode(2, BinaryTreeNode(1), BinaryTreeNode(3)),
        BinaryTreeNode(6, BinaryTreeNode(5),
                       BinaryTreeNode(8, BinaryTreeNode(7), BinaryTreeNode(9))))
    print(level_sum(tree))
