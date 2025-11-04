import random
n=input("Enter your choice:")
l=["snake","water","gun"]
a=random.choice(l)
if a == n:
    print(f"Computer chose {a} and you chose {n}, Draw")
if n=="snake" and a=="gun":
    print(f"Computer chose {a} and you chose {n}, You win")
elif n=="snake" and a=="water":
    print(f"Computer chose {a} and you chose {n}, You lose")
if n=="water" and a=="gun":
    print(f"Computer chose {a} and you chose {n}, You lose")
elif n=="water" and a=="snake":
    print(f"Computer chose {a} and you chose {n}, You win")
if n=="gun" and a=="water":
    print(f"Computer chose {a} and you chose {n}, You lose")
elif n=="gun" and a=="snake":
    print(f"Computer chose {a} and you chose {n}, You win")