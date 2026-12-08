import random

print("=== Game Data Alchemist ===")

lst = ["Alice", "bob", "Charlie", "Hamzh",
       "Saqer", "yamin", "ihsan", "ibrahim"]

print(f"Initial list of players: {lst}")

new_lst = [i.capitalize() for i in lst]
print(f"New list with all names capitalized: {new_lst}")

already_capitalized = [i for i in lst if i.istitle()]
print(f"New list of capitalized names only: {already_capitalized}")

dic = {name: random.randint(0, 1000) for name in new_lst}
print(f"Score dict: {dic}")

sum_vals = sum(dic.values())
avg = sum_vals / len(dic.values())

print(f"Score average is {round(avg, 2)}")

new_dic = {i: j for i, j in dic.items() if j > avg}
print(f"High scores: {new_dic}")
