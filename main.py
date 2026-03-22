from forest_analyzer import count_four_legged_animals

# Test data from the problem description
animals_list = ['lion', 'monkey', 'deer', 'snake', 'elephant']

# Get the result
result = count_four_legged_animals(animals_list)

# Print the output
print(f"Input Animals: {animals_list}")
print(f"Number of animals with four legs: {result}")