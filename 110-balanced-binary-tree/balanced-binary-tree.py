# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        height = {None:0}
        def depth(node):
            if node is None:
                return 0
            height[node] = 1 + max(depth(node.left), depth(node.right))
            return height[node]
        depth(root)

        def check(node):
            if node is None:
                return True
            return (abs(height[node.left]-height[node.right]) <= 1) and check(node.left) and check(node.right)

        return check(root)