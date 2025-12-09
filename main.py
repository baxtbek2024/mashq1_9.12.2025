#1-masala:
nums = []
for i in range(1,11):
    nums.append(i * 2)

print(nums)

#2-masala:
juft = []
for x in range(1,21):
    if x % 2 == 0:
        juft.append(x)

print(juft)

#3-masala:
toq_sonlar = []
for x in range(1,31):
    if x % 2 != 0:
        toq_sonlar.append(x)

print(toq_sonlar)

#4-masala:
royxat = ["apple", "banana", "pear"]
uzunlik = [len(i) for i in royxat]
print(uzunlik)

#5-masala:
sonlar = []
for i in range(1,6):
    sonlar.append(i ** 3)

print(sonlar)

#6-masala:
soz = "so'z"
harflar = [i for i in soz]
print(harflar)
