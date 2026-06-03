
original = [3, 1, 4, 2]
copy_ref = original
original.sort()
print("После sort():", original) 
print("Та же ссылка:", copy_ref is original) 


original2 = [3, 1, 4, 2]
new_sorted = sorted(original2)
print("После sorted():", original2) 
print("Новый список:", new_sorted) 
print("Разные объекты:", original2 is new_sorted)