#BST using Linked List
class Node:
    def __init__(self, value):
        self.left=None
        self.data=value
        self.right=None
class BST:
    cnt = 0

    def __init__(self):
        self.root=None
       
    def insert(self, new_node):
        if self.root is None: ##BST is empty
            self.root=new_node
        else:
            temp=self.root
            while True:
                if new_node.data<temp.data: #left subtree
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                else: #right subree
                    if temp.right is None:
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right
    def del_node(self,rt,val):
        if rt is None:
            return
        if val<rt.data:
            rt.left=self.del_node(rt.left,val)
        elif val>rt.data:
            rt.right=self.del_node(rt.right,val)
        else:
            if rt.left is None: # node with right child only
                return rt.right
            if rt.right is None: #  node with left child only
                return rt.left
    # when node have both left and rignt child
        succ=self.get_successor(rt)
        rt.data=succ.data
        rt.right=self.del_node(rt.right,succ.data)
        return rt

    def get_successor(self,temp):
        temp=temp.right
        while temp is not None and temp.left is not None :
            temp=temp.left
        return temp

     # TRaversing BST to print node value in ascending order
     # Count node
    def inorder(self, rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            if rt.left is None and rt.right is None:
                self.cnt += 1
            print(rt.data, end=" ")
            self.inorder(rt.right)

    # Level - Order TRaversal
    def level_order(self, rt):  # also known as Height of the tree
        if rt is None:
            print("Binary Search Tree is empty")
            return
        arr =[]
        cnt = 0 
        level = 0
        arr.append(rt)
        while cnt < len(arr):
            node_count = len(arr) - cnt # Number of nodes of current level OR level wise node count
            print("\nLevel No :", level, end=" ") 
            for i in range(node_count):
                temp = arr[cnt]
                cnt += 1  # No of nodes visited
                print(temp.data, end=" ")  # Visiting Node
                if temp.left:
                    arr.append(temp.left)
                if temp.right:
                    arr.append(temp.right)
            level += 1


    def preorder(self, rt):
        if rt is None:
            return
        else:
            print(rt.data, end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    def postorder(self, rt):
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data, end=" ")
# search node in tree
    def search(self, key):
        temp = self.root
        while temp:
            if temp.data == key:
                return True
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        return False
   # COunt
    def count_nonleaf(self, rt):
        if rt is None:
            return
        else:
            self.count_nonleaf(rt.left)
            if rt.left is not None or rt.right is not None:
                self.cnt += 1
            self.count_nonleaf(rt.right)

    def count_leaf(self, rt):
            if rt is None:
                return
            else:
                self.count_leaf(rt.left)
                if rt.left is None and rt.right is None:
                    self.cnt += 1
                self.count_leaf(rt.right)

    def count(self, rt):
            if rt is None:
                return
            else:
                self.count(rt.left)
                self.cnt += 1
                self.count(rt.right)

    def findminmax(self):
        temp=self.root
        while temp.left:
            temp=temp.left
        print("\nMin: ", temp.data)
        temp=self.root
        while temp.right:
            temp=temp.right
        print("\nMax: ", temp.data)   

b1=BST()
b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(4))
b1.insert(Node(65))
b1.insert(Node(300))
b1.insert(Node(500))
b1.insert(Node(50))
b1.insert(Node(2000))

print("\nInorder: ")
b1.inorder(b1.root)
# print("\nNo of nodes: ",b1.cnt)
# print("\nCount :", b1.count_nonleaf)
print("\n Level Order : \n")

b1.level_order(b1.root)

print("\nPreorder: ")
b1.preorder(b1.root)
print("\nPostorder: ")
b1.postorder(b1.root)
# b1.findminmax()
b1.del_node(b1.root,65)
print("\nAfter delete:")
b1.inorder(b1.root)

print("\nTOtal number of leaf node:", b1.cnt)

# Serach Function
if b1.search(50):
    print("\n Found the Node")
else:
    print("\n Not Found")

print("\nInorder: ")
b1.inorder(b1.root)
if b1.search(90):
    print("\n Found the Node")
else:
    print("\n Not Found")

b1.count_nonleaf(b1.root)
print("\nTOtal number of leaf node:", b1.cnt)

b1.count(b1.root.left)
print("\nTOtal number of leaf node in subtree:", b1.cnt)

b1.count(b1.root.right)
print("\nTOtal number of leaf node in subtree:", b1.cnt)
