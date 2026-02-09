class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

class linked:
    def __init__(self):
        self.head=None
        self.tail=None
    def createNode(self):
        val=input("enter val  ")
        newNode=Node(val)
        if self.head is None:
            self.tail=self.head=newNode
        else:
            self.tail.next=newNode
            self.tail=newNode
    
    def insertAtBeg(self):
        val=input("enter to insert at beg  ")
        newNode=Node(val)
        if self.head==None:
            self.head=self.tail=newNode
        else:
            newNode.next=self.head
            self.head=newNode

    def insertAtEnd(self):
        val=input("enter to insert at end ")
        newNode=Node(val)
        if self.head==None:
            self.head=self.tail=newNode
        else:
            self.tail.next=newNode
            self.tail=newNode


    def insertatpos(self):
        val=input("enter to insert at end ")
        newNode=Node(val)
        pos=int(input("enter the pos you want to insert "))
        if self.head==None:
            self.head=self.tail=newNode
        
        else:
            len=0
            temp=self.head
            while(len!=pos-1):
                temp=temp.next
                len+=1
            newNode.next=temp.next
            temp.next=newNode


    def delAtbeg(self):
        if self.head==None:
            print("nothing to delete")
        else:
            self.head=self.head.next

    def delatend(self):
        if self.head==None:
            print("nothing to delete")
        else:
            temp=self.head
            while(temp.next!=self.tail):
                temp=temp.next
            #self.tail=temp
            temp.next=None
            # self.tail.next=None


    def print(self):
        temp=self.head
        while temp!=None:
            print(temp.val,end="->")
            temp=temp.next
        print("none")

ll= linked()
ll.createNode()
ll.createNode()
ll.createNode()
ll.insertAtBeg()
ll.insertAtEnd()

ll.print()
ll.delAtbeg()

ll.print()
ll.delatend()
ll.print()

ll.insertatpos()
ll.print()


