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

def subtree_width(height):
    if height <= 0:
        return 0
    if height == 1:
        return 3
    return 2 * subtree_width(height - 1) + 3

def get_height(node):
    if node is None:
        return 0
    return 1 + max(get_height(node.left), get_height(node.right))

def nice_print(node):
    def display(node, prefix="", is_left=True):
        if node is not None:
            if node.right is not None:
                new_prefix = prefix + ("     " if is_left else "|    ")
                display(node.right, new_prefix, False)
            connector = "|--- " if is_left else "|--- "
            print(prefix + connector + str(node.value))
            if node.left is not None:
                new_prefix = prefix + ("|    " if is_left else "     ")
                display(node.left, new_prefix, True)

    if node:
        display(node, "", True)


if __name__ == "__main__":
    tree = build_sample_tree()
    nice_print(tree)
