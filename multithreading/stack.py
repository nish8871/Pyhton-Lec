#stack
#add pop peek 


#stack using list

class stack:
    def __init__(self):

        self.s=[]
        self.top=-1


    def add(self,n):
        self.top+=1
        self.s.append(n)
        return self.s

    def pop(self):
        if self.top==-1:
            print("empty stack")
        else:
            print(self.s[self.top])
            self.s.pop()
            self.top-=1
    
    def peek(self):
        print(self.s[self.top])

stack1=stack()

print(stack1.add(10))
print(stack1.add(20))
stack1.peek()
stack1.pop()
print(stack1.s)