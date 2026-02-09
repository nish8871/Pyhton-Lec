import random

person=[
   "Virat",
   "PM Modi",
   "Amit Shah",
   "Arnab",
   "Anushka",
   "Nitin"
]

action=[
    "declare war","celebrate ipl match","dance","eats","fight in parliament","loss the respect"

]

places=["red fort","delhi","kashmir","mumbai taj","Pm house","No where"]


while True:
    p=random.choice(person)
    a=random.choice(action)
    pl=random.choice(places)

    print(f" Breaking News : {p} {a}  in {pl} .")

    user=input("Do you want more news Yes/No : ").strip().lower()
    if user == "no":
        break
    

print("Thank You For Paperazi News !!!! Visit Again :) ")
