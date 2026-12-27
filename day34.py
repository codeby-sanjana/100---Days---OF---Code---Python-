
# Day 34: Dictionary Methods

info = {
    'name': 'Sanjana',
    'age': 18,
    'eligible': True
}

print(info)

# 1. update() method
info.update({'age': 19})
info.update({'DOB': 2008})
print(info)

# 2. clear() method
# info.clear()
# print(info)

# 3. pop() method
info.pop('eligible')
print(info)

# 4. popitem() method
info.popitem()
print(info)

# 5. del keyword
del info['age']
print(info)
