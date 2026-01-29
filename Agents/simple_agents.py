def simple_reflex_agent(percept):
    """
    A Simple Reflex Agent for the Vacuum-cleaner world.
    
    Args:
        percept (tuple): A tuple containing (location, status). 
                         e.g., ('A', 'Dirty') or ('B', 'Clean')
    
    Returns:
        str: The action to perform ('Left', 'Right', 'Suck', or 'NoOp').
    """
    
    location, status = percept
    
    # --- Condition-Action Rules (Logic from Slide 5) ---
    
    # Rule 1 & 2: If the current square is Dirty, Suck it up.
    # Matches Slide 5: [A, Dirty] -> Suck, [B, Dirty] -> Suck
    if status == 'Dirty':
        return 'Suck'
    
    # Rule 3: If we are in A and it's Clean, move to B.
    # Matches Slide 5: [A, Clean] -> Right
    elif location == 'A':
        return 'Right'
    
    # Rule 4: If we are in B and it's Clean, move to A.
    # Matches Slide 5: [B, Clean] -> Left
    elif location == 'B':
        return 'Left'
        
    # Default case (though the vacuum world is usually 2 squares)
    else:
        return 'NoOp'

# --- Simulation / Testing the Agent ---

# Defining the test cases based on Slide 5 table 
test_percepts = [
    ('A', 'Clean'),  # Expect: Right
    ('A', 'Dirty'),  # Expect: Suck
    ('B', 'Clean'),  # Expect: Left
    ('B', 'Dirty')   # Expect: Suck
]

print(f"{'Percept':<15} | {'Action'}")
print("-" * 25)

for p in test_percepts:
    action = simple_reflex_agent(p)
    print(f"{str(p):<15} | {action}")