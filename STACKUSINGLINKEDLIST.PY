class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack():
    def __init__ (self):
        self.top=None

    def push(self):
        n=int(input('enter element to be inserted'))
        new=Node(n)
        if self.top is None:
            self.top=new
            self.top.next=None
        else:
            new.next=self.top
            self.top=new

    def pop(self):
        if self.top is None:
            print('stack is empty')

        elif self.top.next is None:
            print('popped elemnt is',self.top.data)
            self.top=None

        else:
            temp=self.top
            print('popped element elment is',self.top.data)
            self.top=temp.next
            temp=None


    def display(self):
        if self.top is None:
            print('stack is empty')
        else:
            temp=self.top
            while temp is not None:
                print(temp.data) 
                temp=temp.next

s=Stack()
while(1):
    print('enter the below options \n1-push operation \n2-pop operation \n3-display operation \nenter any key to exit')
    n=int(input('enter your option'))
    if n==1:
        s.push()
    elif n==2:
        s.pop()
    elif n==3: 
        s.display()
    else:
        print('option is not avilable')
        break   