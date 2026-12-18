str = " Softvisc Lobate"

dict = {}
for char in str.split():
    if char in dict:
        dict[char] += 1
    else:
        dict[char] = 1
print(dict)