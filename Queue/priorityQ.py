class node:
    def __init__(self,value,pr):
        self.data=value
        self.priority=pr
        self.next=None
class priorityQueue:
    def __init__(self):
        self.front=self.rear=None
    def enqueue(self,newnode):
        if self.front==None:  #first node to be inserted
            self.front=newnode
            return
        

        if self.front.priority>newnode.priority:  #first position
            newnode.next=self.front
            self.front=newnode     
            return
        else:
            temp=self.front
            while temp:
                if newnode.priority<=temp.priority:
                    break 
                else:
                    prev=temp
                    temp=temp.next
                prev.next=newnode
                newnode.next=temp
    def display(self):
        temp=self.front
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()
#create priority queue
pq=priorityQueue()
pq.enqueue(node(100,2))     
pq.enqueue(node(500,4))  
pq.enqueue(node(300,3))     
pq.enqueue(node(200,1))     
pq.enqueue(node(60,5)) 
pq.display()              

            