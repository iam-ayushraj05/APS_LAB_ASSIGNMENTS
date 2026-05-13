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

def evaluate(node):
    if node.left is None and node.right is None:
        return node.value
    left_val = evaluate(node.left)
    right_val = evaluate(node.right)
    op = node.value
    if op == "+": return left_val + right_val
    if op == "-": return left_val - right_val
    if op == "*": return left_val * right_val
    if op == "/": return left_val / right_val


if __name__ == "__main__":
    tree = BinaryTreeNode("+",
        BinaryTreeNode(3),
        BinaryTreeNode("*",
            BinaryTreeNode(7),
            BinaryTreeNode("-", BinaryTreeNode(7), BinaryTreeNode(1))))
    print("Result:", evaluate(tree))
