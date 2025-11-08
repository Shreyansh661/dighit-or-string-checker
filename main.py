num_or_alpha = input("please enter a number or a alphabet: ")
if ('A'<= num_or_alpha <='Z') or ('a'<= num_or_alpha <='b'):
    print(f"{num_or_alpha} is a alphabet")
else:
    print(f"{num_or_alpha} is a digit")