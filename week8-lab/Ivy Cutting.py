'''
UNDERSTAND:
    - Input: Binary tree
    - Output: List of the rightmost leaf nodes down the tree

PLAN:
    - Edge Case: If there is no right node is None, return root
    - Create an empty list
    - while there a right leaf, append list 
    - go until there is no more right nodes
'''
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

def right_vine(root):
    right_list = []

    current = root
    if not root:
            return right_list

    right_list.append(current.val)

    while current.right is not None:
        right_list.append(current.right.val)
        current = current.right
    
    return right_list

"""
        Root
      /      \
    Node1    Node2
  /         /    \
Leaf1    Leaf2  Leaf3
"""
ivy1 = TreeNode("Root", 
                TreeNode("Node1", TreeNode("Leaf1")),
                TreeNode("Node2", TreeNode("Leaf2"), TreeNode("Leaf3")))

"""
      Root
      /  
    Node1
    /
  Leaf1  
"""
ivy2 = TreeNode()

print(right_vine(ivy1))
print(right_vine(ivy2))