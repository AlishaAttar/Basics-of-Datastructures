class node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
#bst=node(10)
#print(bst.data)
#print(bst.right)
#print(bst.left)  
class bst:
    def __init__(self):
        self.rt=None
    def insert(self,data):
        new_node=node(data)
        if self.rt is None:  #if the tree is empty
            self.rt=new_node
            return
        temp=self.rt  #to search through the tree
        while True:   

            if data<temp.data:  
                if temp.left==None:
                    temp.left=new_node
                    return
                temp=temp.left
            elif   data>temp.data:
                        if temp.right==None:
                            temp.right=new_node
                            return
                        temp=temp.right
               



bst1=bst()
bst1.insert(100)
print(bst1.rt)              

        