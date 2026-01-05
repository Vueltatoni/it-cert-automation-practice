#!/usr/bin/env python3

import re

def validate_user(username, minlen):
    """Checks if the received username matches the required conditions."""
    if type(username) != str:
        raise TypeError("username must be a string")
    if minlen < 1:
        raise ValueError("minlen must be at least 1")
    
    # Usernames can't be shorter than minlen
    if len(username) < minlen:
        return False
    # Usernames can only use letters, numbers, dots and underscores
    if not re.match('^[a-z0-9._]*$', username):
        return False
    # Usernames can't begin with a number
    if username[0].isnumeric():
        return False
    return True


import re

def validate_user(username: str, minlen: int) -> bool:
    """Checks if the received username matches the required conditions.

    Conditions:
    1. Must be a string.
    2. Minimum length specified by `minlen` (must be at least 1).
    3. Can only use lowercase letters (a-z), numbers (0-9), dots (.), and underscores (_).
    4. Cannot begin with a number, dot, or underscore.
    """
    if not isinstance(username, str): # More Pythonic than type() != str
        raise TypeError("username must be a string")
    if minlen < 1:
        raise ValueError("minlen must be at least 1")
    
    # 2. Usernames can't be shorter than minlen
    if len(username) < minlen:
        return False

    # Combined Regex for:
    # 3. Usernames can only use letters, numbers, dots and underscores
    # 4. Usernames can't begin with a number, dot, or underscore.
    #    - ^[a-z]: Starts with a lowercase letter.
    #    - [a-z0-9._]*: Followed by zero or more lowercase letters, numbers, dots, or underscores.
    #    - $: Matches the end of the string.
    #    - re.fullmatch: Ensures the *entire* string matches the pattern, not just the beginning.
    
    # The original regex: ^[a-z0-9._]*$
    # The problematic characters at the start: numbers, ., _

    # Let's construct a regex that explicitly starts with an allowed character
    # (a lowercase letter) and then allows the rest.
    pattern = r'^[a-z][a-z0-9._]*$' 
    # Explanation:
    # ^       - Start of the string
    # [a-z]   - Must start with a lowercase letter (a-z)
    # [a-z0-9._]* - Followed by zero or more lowercase letters, numbers, dots, or underscores
    # $       - End of the string

    if not re.fullmatch(pattern, username): # Use fullmatch for strict entire string matching
        return False
    
    # All checks passed
    return True

# Test cases
print(f"'blue.kale', 3: {validate_user('blue.kale', 3)}")        # Expected: True, Actual: True
print(f"'.blue.kale', 3: {validate_user('.blue.kale', 3)}")      # Expected: False, Actual: False (Fixed)
print(f"'_red_quinoa', 4: {validate_user('_red_quinoa', 4)}")    # Expected: False, Actual: False (Fixed)
print(f"'red_quinoa', 4: {validate_user('red_quinoa', 4)}")      # Expected: True, Actual: True
print(f"'1invalid', 3: {validate_user('1invalid', 3)}")          # Expected: False, Actual: False (Starts with number)
print(f"'valid.user123', 5: {validate_user('valid.user123', 5)}") # Expected: True, Actual: True
print(f"'longusername', 15: {validate_user('longusername', 15)}") # Expected: False, Actual: False (Too short)
print(f"'Invalid!char', 3: {validate_user('Invalid!char', 3)}")  # Expected: False, Actual: False (Contains '!')
print(f"'empty', 1: {validate_user('empty', 1)}")                # Expected: True, Actual: True
print(f"'', 1: {validate_user('', 1)}")                          # Expected: False, Actual: False (Too short)

# Testing edge cases for exceptions
try:
    validate_user(123, 3)
except TypeError as e:
    print(f"TypeError caught: {e}") # Expected: TypeError caught: username must be a string

try:
    validate_user("user", 0)
except ValueError as e:
    print(f"ValueError caught: {e}") # Expected: ValueError caught: minlen must be at least 1

