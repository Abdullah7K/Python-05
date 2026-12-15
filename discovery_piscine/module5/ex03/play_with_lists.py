
original_list = [2, 8, 9, 48, 8, 22, -12, 2]
new_list = []
seen = set()

for number in original_list:
    if number > 5 and number + 2 not in seen:
        new_list.append(number + 2)
        seen.add(number + 2)

print(original_list)
print("{" + ", ".join(map(str, new_list)) + "}")
