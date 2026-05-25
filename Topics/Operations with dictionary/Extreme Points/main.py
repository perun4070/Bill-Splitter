# The following line creates a dictionary from the input. Do not modify it, please
test_dict = json.loads(input())

# Work with the 'test_dict'
min_dict = min(test_dict, key = test_dict.get)
max_dict = max(test_dict, key = test_dict.get)

print(f'min: {min_dict}')
print(f'max: {max_dict}')