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

def is_bst(node, min_val=float("-inf"), max_val=float("inf")):
    if node is None:
        return True
    if node.value <= min_val or node.value >= max_val:
        return False
    return is_bst(node.left, min_val, node.value) and is_bst(node.right, node.value, max_val)


if __name__ == "__main__":
    tree = build_sample_tree()
    print("Is BST:", is_bst(tree))
    tree.left.left.value = 10
    print("Is BST (broken):", is_bst(tree))
