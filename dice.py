import random

count = int(input("Сколько раз бросить кубик? "))

for i in range(count):
    print(f"Бросок {i+1}: {random.randint(1, 6)}")
