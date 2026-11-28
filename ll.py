class node:
    def __init__(self,value):
        self.data=value
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
    def append(self,new_node):
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while(temp.next):
                temp=temp.next
            temp.next=new_node
    def insert(self,new_node,pos):
        if pos ==1 :
            new_node.next=self.head
            self.head=new_node
        else:
            p=1
            temp=self.head
            while(p!=pos-1):
                temp=temp.next
                p+=1
            new_node.next=temp.next
            temp.next=new_node    
    def delete(self,value):
        temp=self.head
        prev=None
        if temp.data==value:
            self.head=self.head.next
        else:
            while(temp and temp.data!=value):
                prev=temp
                temp=temp.next
            if temp==None:
                print("Value dosent exist in the linked list")
                return
            prev.next=temp.next
            temp=None
    def print(self):
        print("List elements:")
        temp=self.head
        while(temp) :
            print(temp.data,end=" ")  
            temp=temp.next
l1=linkedlist()
n1=node(10)
l1.append(n1)
l1.append(node(20))   
l1.append(node(30))
l1.append(node(40))
l1.append(node(60))
l1.append(node(70))
l1.append(node(80)) 
l1.print()
print("after inserting at pos 5:")  
l1.insert(node(50),5)  
l1.print()         
print("after deleting 40")
l1.delete(40)
l1.print()

                        
