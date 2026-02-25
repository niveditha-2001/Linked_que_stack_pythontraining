class Node:
    def __init__(self,x):
        self.data=x
        self.next=None
class stack:
    def __init__(self):
        self.top=None
    def push(self):
        x=int(input('enter the element to inserted into stak'))
        new=Node(x)
        if self.top is None:
            self.top=new
            self.top.next=None
        else:
            new.next=self.top
            self.top=new
    def pop(self):
        if self.top is None:
            print("stack is empty")
        elif self.top.next is None:
            print("popped element is",self.top.data)
            print("______________")
            self.top=None
        else:
            temp=self.top
            print("popped element is",self.top.data)
            print("_______________")
            self.top=temp.next
            temp=None
    def display(self):
        if self.top is None:
            print("stack is empty")
            print("_______________")
        else:
            print("Elements of the stack are")
            temp=self.top
            while temp:
                print(temp.data)
                temp=temp.next
            print("Top of the stack is:",self.top.data)
            print("----------------------")
s=stack()
while(1):
    print("Enter the option below\n1-push operation\n2-pop operation\n3-display\n4-exit")
    option=int(input('enter the option'))
    if option==1:
        print("push operation")
        s.push()
    elif option==2:
        print("pop operation")
        s.pop()
    elif option==3:
        print("display")
        s.display()
    else:
        break
