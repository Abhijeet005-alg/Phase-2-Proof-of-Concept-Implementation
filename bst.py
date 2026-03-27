class BSTNode:
    def __init__(self, key, product):
        self.key = key
        self.product = product
        self.left = None
        self.right = None


class BinarySearchTree:
    """
    BST for ranking products by score
    """

    def __init__(self):
        self.root = None

    def insert(self, root, key, product):
        if root is None:
            return BSTNode(key, product)

        if key < root.key:
            root.left = self.insert(root.left, key, product)
        else:
            root.right = self.insert(root.right, key, product)

        return root

    def inorder(self, root, result):
        if root:
            self.inorder(root.left, result)
            result.append((root.product, root.key))
            self.inorder(root.right, result)

    def get_sorted_products(self):
        result = []
        self.inorder(self.root, result)
        return result
