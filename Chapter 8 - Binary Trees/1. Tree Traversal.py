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

def inorder(node, action):
    if node:
        inorder(node.left, action)
        action(node)
        inorder(node.right, action)

def preorder(node, action):
    if node:
        action(node)
        preorder(node.left, action)
        preorder(node.right, action)

def postorder(node, action):
    if node:
        postorder(node.left, action)
        postorder(node.right, action)
        action(node)

def to_list(node):
    result = []
    inorder(node, lambda n: result.append(n.value))
    return result

def to_list_preorder(node):
    result = []
    preorder(node, lambda n: result.append(n.value))
    return result

def to_list_postorder(node):
    result = []
    postorder(node, lambda n: result.append(n.value))
    return result


if __name__ == "__main__":
    tree = build_sample_tree()
    print("Inorder:", to_list(tree))
    print("Preorder:", to_list_preorder(tree))
    print("Postorder:", to_list_postorder(tree))
