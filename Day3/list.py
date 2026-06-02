import random;

namesAsCSV = input("give me all the names\n")

names = namesAsCSV.split(", ")

print(names)

random_name =  random.choice(names)

print(random_name)