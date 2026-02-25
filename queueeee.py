class Node:
    def __init__(self,x):
        self.data=x
        self.next=None
class queue:
    def __init__(self):
        self.front=None
        self.rear=None
    def enqueue(self):
        x=int(input('enter element to be inserted into queue'))
        new=Node(x)
        if self.front is None:
            self.front=new
            self.rear=new
        else:
            self.rear.next=new
            self.rear=new
    def dequeue(self):
        if self.front is None:
            print("queue is empty")
        elif self.front.next is None:
            print("Popped element is:",self.front.data)
            print("----------------------------------")
            self.front=None
        else:
            temp=self.front
            print("popped element is:",self.front.data)
            print("--------------------")
            self.front=temp.next
            temp=None
    def display(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Elemen")