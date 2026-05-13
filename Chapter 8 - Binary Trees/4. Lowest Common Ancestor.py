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

def find_lca(node, value1, value2):
    if node is None:
        return None
    if value1 < node.value and value2 < node.value:
        return find_lca(node.left, value1, value2)
    if value1 > node.value and value2 > node.value:
        return find_lca(node.right, value1, value2)
    return node


if __name__ == "__main__":
    tree = build_sample_tree()
    lca = find_lca(tree, 1, 5)
    print("LCA of 1 and 5:", lca.value)
    lca = find_lca(tree, 1, 3)
    print("LCA of 1 and 3:", lca.value)
