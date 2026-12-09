#7 14 28 56 112 224

number = 7
while number <= 228:
    print(number,end=" ")
    number *=2

#2 6 12 20 30 42
count = 2
result = 4

while count <= 50:
    print(count,end=" ")
    count += result
    result += 2

#3 9 27 81 243


number = 3

while number <=243:
    print(number,end=" ")
    number*=3

#1, 11, 111, 1111, 11111
result = 1
count = 1

while result <=111111:
    print(result,end=" ")
    result = result +(10**count)
    count += 1

#1, 4, 9, 16, 25, 36, 49

num = 1

while num <=7:
    print(num ** 2,end=" ")
    num += 1

#1, 3, 6, 10, 15, 21, 28


i = 1
num = 0

while i <=7:
    num += i
    print(num,end=" ")
    i += 1

