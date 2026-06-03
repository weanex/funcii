
my_list = [1, 2, 5, 8, 3, 0]
new_list1 = [x for x in my_list if x < 5]


new_list2 = [x / 2 for x in my_list]

new_list3 = [x * 2 for x in my_list if x > 17]


n = int(input("Введите число: "))
squares = [i**2 for i in range(n + 1)]


nums = [int(x) for x in input("Введите числа через пробел: ").split()]
squares_line = " ".join(str(x**2) for x in nums)
print(squares_line)


odd_squares_no9 = " ".join(str(x**2) for x in [int(i) for i in input().split()] if x % 2 != 0 and str(x**2)[-1] != '9')
print(odd_squares_no9)