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

def rotate_left(node):
    new_root = node.right
    node.right = new_root.left
    new_root.left = node
    return new_root

def rotate_right(node):
    new_root = node.left
    node.left = new_root.right
    new_root.right = node
    return new_root

def to_list_inorder(node):
    if not node: return []
    return to_list_inorder(node.left) + [node.value] + to_list_inorder(node.right)


if __name__ == "__main__":
    tree = build_sample_tree()
    print("Before:", to_list_inorder(tree))
    rotated = rotate_left(tree)
    print("After left rotation:", to_list_inorder(rotated))
