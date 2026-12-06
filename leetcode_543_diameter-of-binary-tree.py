'''
The diameter of a binary tree is defined as the length of the longest path between any two nodes within the tree. The path does not necessarily have to pass through the root.

The length of a path between two nodes in a binary tree is the number of edges between the nodes. Note that the path can not include the same node twice.

Given the root of a binary tree root, return the diameter of the tree.

Example 1:



Input: root = [1,null,2,3,4,5]

Output: 3
Explanation: 3 is the length of the path [1,2,3,5] or [5,3,2,4].

Example 2:

Input: root = [1,2,3]

Output: 2
Constraints:

1 <= number of nodes in the tree <= 100
-100 <= Node.val <= 100
'''


#the core idea is to find the height of each subtree andd add them together
#we use dfs to implement this 


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        self.res = 0 #this will be used to store our diameter

        def dfs(curr): #we are creating the dfs function which will take one variable 

            #base case
            if not curr:
                return 0 #if there is nothing return the height to be 0 

            left = dfs(curr.left) #this will calculate the height of the left sub tree
            right  = dfs(curr.right) #this will calc the height of right sub tree

            self.res = max(self.res , left + right)

            #remember our dfs function is used to calculate height and not to calc the diameter itself
            return 1 + max(left , right) 

        dfs(root) #calling the function
        return self.res