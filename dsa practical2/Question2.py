#Q. 2 Write a program to perform the following operations on a Linear Queue

#1. Enqueue an element into the queue  
#2. Dequeue an element from the queue  
#3. Display 
#4. Reverse the queue using stack 
#5. Merge two queues into one. 
#6. Check if two queues are identical
class Queue:
    def __init__(self):
        self.queue = []

   
    def enqueue(self, val):
        self.queue.append(val)

   
    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            print("Dequeued element:", self.queue.pop(0))

  
    def display(self):
        if len(self.queue) == 0:
            print("Queue is empty")
        else:
            print(self.queue)

   
    def reverse(self):
        stack = []

        while len(self.queue) > 0:
            stack.append(self.queue.pop(0))

        while len(stack) > 0:
            self.queue.append(stack.pop())

        print("Reversed queue:", self.queue)

    def merge(self, q2):
        q3 = Queue()
        q3.queue = self.queue + q2.queue
        return q3

    
    def identical(self, q2):
        if self.queue == q2.queue:
            print("Queues are identical")
        else:
            print("Queues are not identical")



q1 = Queue()
q2 = Queue()

q1.enqueue(10)
q1.enqueue(20)
q1.enqueue(30)
q1.enqueue(40)

q2.enqueue(10)
q2.enqueue(20)
q2.enqueue(30)
q2.enqueue(40)

print("Queue 1:")
q1.display()

print("Queue 2:")
q2.display()

q1.identical(q2)

q1.dequeue()

print("After dequeue:")
q1.display()

q1.reverse()

q3 = q1.merge(q2)

print("Merged Queue:")
q3.display()

q1.identical(q2)
