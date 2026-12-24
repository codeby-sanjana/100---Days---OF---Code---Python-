
# Day 33: Python Dictionaries

# Creating a dictionary
info = {
    'name': 'Sanjana',
    'age': 19,
    'eligible': True
}

print(info)

# I. Accessing single values
print(info['name'])
print(info.get('eligible'))

# II. Accessing multiple values
print(info.values())

# III. Accessing keys
print(info.keys())

# IV. Accessing key-value pairs
print(info.items())
