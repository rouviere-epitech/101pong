tab = ["test", "test2", "test3", "test4"]
str = "1 2 3"
# str = input("Veuillez entrer les données")
x = 0
i = 0
a = 0

while i != len(str):
    if str[i] == " ":
        a = 0
        x+=1
    tab[x] = str[i]
    i+=1
    a+=1

print(tab[0])
print(tab[1])
print(tab[2])