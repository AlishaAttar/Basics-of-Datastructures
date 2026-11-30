class node:
    def __init__(self,value):
        self.data=value
        self.right=None
        self.left=None
#bst=node(10)
#print(bst.data)
#print(bst.right)
#print(bst.left)  
class bst:
    def __init__(self):
        self.rt=None
    def insert(self,new_node):
        if self.rt is None:
            self.rt=new_node 
        elif new_node.data<self.rt:
            self.left=new_node.data
        else :
            self.right=new_node.data    



bst1=bst()
bst1.insert(100)
print(bst1.rt)              

        