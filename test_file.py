
with open("note.txt", "w") as f:
    f.write("Меня зовут Арсений\n")
    f.write("Я учусь на DevOps\n")

with open("note.txt", "r") as f:
    print(f.read())
