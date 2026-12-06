#trees

'''binary search tree insert and remove''' 

#the beginning of tree is called 'root' the ends are called 'leaves' 

#insertion - u always insert at the end, like u insert a leaf 
#to the left of the root , the values are less and to the right of the root the values are higher than the root 

'''binary trees'''

#the ends are called leaves
#binary trees can't have cycles
#the connected nodes have parent and child relationship
#heights - a leaf node has height of 1  


#depth first searh  - dfs
#u first go as deep as we can (first in left tree) and then we go to the rightsubtree as deep as we can 


#printing in order(this will look like a sorted array/list)
def inorder(root):
    if not root:
        return
    inorder(root.left)
    print(root.val)
    inorder(root.right)


#preorder dfs - u print the parent first and then iterate its children
def preorder(root):
    if not root:
        return
    print(root.val)
    preorder(root.left)
    preorder(root.right)

#postorder dfs - u print the parent at last , first go through its children 
def postorder(root):
    if not root:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.val)
