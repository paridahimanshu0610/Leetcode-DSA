# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def depth(self, node, height):
        if node is None:
            return 0
        height[node] = 1 + max(self.depth(node.left, height), self.depth(node.right, height))
        return height[node]

    def isBalanced(self, root: TreeNode | None) -> bool:
        if root is None:
            return True

        height = {None:0}
        self.depth(root, height)

        return (abs(height[root.left]-height[root.right]) <= 1) and self.isBalanced(root.left) and self.isBalanced(root.right)