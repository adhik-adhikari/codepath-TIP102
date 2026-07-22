class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

def right_vine(root):
    right_list = []
    current = root
    if current.right is None:
        return current

    right_list