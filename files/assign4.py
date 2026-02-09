d1={}

user=""
while(user!="0"):
    user=input('''
      A. ADD
      B. UPDATE
      C. SEARCH
      D- DISPLAY
      0- EXIT
      ''')

    if user.upper()=='A':
        key=input("enter name ")
        val=int(input("enter mark "))
        d1[key]=val

    elif user.upper()=='B':
        key=input("enter key ")
        val=int(input("enter val "))

        #if key in d1:
        d1[key]=val
    
        
    elif user.upper()=='C':
        key=input("enter key to be searched ")

        if key in d1:
            print(d1[key])
        else:
            print("no such key found ")

    elif user.upper()=='D':

        print(d1)
    elif user!='0':
        print("invalid operation please use A,B,C,D OR 0 ")



print(d1)

with open("sample.txt","a") as f:

    for i,j in d1.items():
        f.write(f"{i} {j} "+"\n")

    
with open("sample.txt","r") as f:

    d=f.read()
    print(d)
