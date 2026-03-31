class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Queue():
    def __init__(self):
        self.front=None
        self.rear=None




    def enquee(self):
        n=int(input('enter number'))
        newnode=Node(n)
        if self.front is None:
            self.front=newnode
            self.rear=newnode
        else:
            self.rear.next=newnode
            self.rear=newnode

    def dequee(self):
        if self.front is None:
            print('satck is empty')

        elif self.front.next is None:
            print('popped element is',self.front.data)
            self.front=None

        else:
            temp=self.front
            print('popped element is',self.front.data)
            self.front=temp.next
            temp=None    


    def display(self):
        if self.front is None:
            print('stack is empty')

        else:
            temp=self.front
            while temp is not None:
                print(temp.data)
                temp=temp.next            


q=Queue() 
while(1):
    print('enter the below options \n1-push operation \n2-pop operation \n3-display operation \nenter any key to exit')
    n=int(input('enter your option'))
    if n==1:
        q.enquee()
    elif n==2:
        q.dequee()    
    elif n==3: 
        q.display()
    else:
        print('option is not avilable')
        break            

            


