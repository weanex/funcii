one = 5
two = 4
three = 0

def to_roman(num):
    values = [1000, 500, 100, 50, 10, 5, 1]
    symbols = ["M", "D", "C", "L", "X", "V", "I"]
   
    roman_nums = {
        1: "I", 2: "II", 3: "III", 4: "IV", 5: "V",
        6: "VI", 7: "VII", 8: "VIII", 9: "IX", 10: "X",
        20: "XX", 30: "XXX", 40: "XL", 50: "L",
        60: "LX", 70: "LXX", 80: "LXXX", 90: "XC"
    }
    if num in roman_nums:
        return roman_nums[num]
    if num < 20:
        return "X" + roman_nums[num - 10]
    tens = (num // 10) * 10
    units = num % 10
    return roman_nums[tens] + (roman_nums[units] if units else "")

def roman():
    global three
    three = one + two
    print(f"{to_roman(one)} + {to_roman(two)} = {to_roman(three)}")