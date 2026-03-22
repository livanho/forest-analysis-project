def count_four_legged_animals(animals: list) -> int:
    """
    Analyzes an array of animals and counts how many have exactly four legs.
    
    Time Complexity: O(n) - We iterate through the list of n animals once.
    Space Complexity: O(m) - Where m is the number of unique animal types in our map.
    """
    
    # Predefined data map for constant time lookup
    LEG_COUNT_MAP = {
        'lion': 4, 'deer': 4, 'elephant': 4, 'horse': 4, 'dog': 4, 'cat': 4,
        'monkey': 2, 'parrot': 2, 'ostrich': 2,
        'snake': 0, 'worm': 0,
        'spider': 8, 'ant': 6, 'centipede': 100
    }
    
    four_leg_count = 0
    
    for animal in animals:
        # Step 1: Normalize input (handle case sensitivity)
        # Step 2: Look up leg count. Default to None if animal is unknown.
        name_clean = animal.strip().lower()
        legs = LEG_COUNT_MAP.get(name_clean)
        
        # Step 3: Check if it meets the criteria
        if legs == 4:
            four_leg_count += 1
            
    return four_leg_count