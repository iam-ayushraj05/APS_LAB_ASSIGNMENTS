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

def reconstruct_from_sorted(values):
    if not values:
        return None
    mid = len(values) // 2
    node = BinaryTreeNode(values[mid])
    node.left = reconstruct_from_sorted(values[:mid])
    node.right = reconstruct_from_sorted(values[mid+1:])
    return node

def reconstruct(preorder_values, inorder_values):
    if not preorder_values or not inorder_values:
        return None
    root_val = preorder_values[0]
    root = BinaryTreeNode(root_val)
    mid = inorder_values.index(root_val)
    root.left = reconstruct(preorder_values[1:mid+1], inorder_values[:mid])
    root.right = reconstruct(preorder_values[mid+1:], inorder_values[mid+1:])
    return root

def inorder_list(node):
    if not node: return []
    return inorder_list(node.left) + [node.value] + inorder_list(node.right)


if __name__ == "__main__":
    tree = reconstruct_from_sorted([1,2,3,4,5,6,7])
    print("From sorted:", inorder_list(tree))
    tree2 = reconstruct([4,2,1,3,6,5,7], [1,2,3,4,5,6,7])
    print("From pre/in:", inorder_list(tree2))
