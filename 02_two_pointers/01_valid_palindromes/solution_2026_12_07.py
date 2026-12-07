
"""
============================================================
Blind 75 — Valid Palindrome
Pattern: Two Pointers
Difficulty: Easy
============================================================

PROBLEM
-------
Given a string s, determine whether it is a palindrome,
considering only alphanumeric characters and ignoring
case differences.

A palindrome is a string that reads the same forward
and backward.

Alphanumeric characters include:
    - Letters (a-z, A-Z)
    - Numbers (0-9)

All other characters, including spaces and punctuation,
should be ignored.

Return True if s is a palindrome.
Otherwise, return False.

#! Your algorithm should run in:

    Time Complexity: O(n)
    Auxiliary Space Complexity: O(1)

------------------------------------------------------------
EXAMPLES
------------------------------------------------------------

Example 1:
    Input:  s = "A man, a plan, a canal: Panama"
    Output: True

    Explanation:
    After removing non-alphanumeric characters and
    converting to lowercase:

        "amanaplanacanalpanama"

    The string reads the same forward and backward.

Example 2:
    Input:  s = "race a car"
    Output: False

    Explanation:
    After removing spaces:

        "raceacar"

    The string does not read the same forward and backward.

Example 3:
    Input:  s = " "
    Output: True

    Explanation:
    There are no alphanumeric characters to compare.
    An empty string is considered a palindrome.

------------------------------------------------------------
CONSTRAINTS
------------------------------------------------------------

    1 <= s.length <= 2 * 10^5
    s consists only of printable ASCII characters.

------------------------------------------------------------
TWO POINTERS APPROACH
------------------------------------------------------------

Use two pointers to compare characters from opposite ends
of the string.

    left  -> Starts at the beginning of the string.
    right -> Starts at the end of the string.

Move the pointers toward each other while:

    1. Skipping non-alphanumeric characters.
    2. Comparing characters without case sensitivity.
    3. Returning False if a character mismatch is found.

If the pointers meet or cross without finding a mismatch,
the string is a palindrome.

------------------------------------------------------------
FUNCTION TEMPLATE
------------------------------------------------------------
"""

def isPalindrome(s: str) -> bool:

    # --------------------------------------------------------
    # STEP 1: Initialize two pointers
    # --------------------------------------------------------

    # Your code here
    left = 0
    right = len(s) - 1
    

    # --------------------------------------------------------
    # STEP 2: Move pointers past non-alphanumeric characters
    # --------------------------------------------------------

    # Your code here
    while left < right:
    
        # Skip non-alphanumeric characters on the left
        while left < right and not s[left].isalnum():
            left += 1

        # Skip non-alphanumeric characters on the right
        while left < right and not s[right].isalnum():
           right -= 1
        
    # --------------------------------------------------------
    # STEP 3: Compare characters (ignore case)
    # --------------------------------------------------------

        if s[left].lower() != s[right].lower():
           return False

    # --------------------------------------------------------
    # STEP 4: Move pointers toward each other
    # --------------------------------------------------------

        # Your code here
        left += 1
        right -= 1
       

    # --------------------------------------------------------
    # STEP 5: Return the result
    # --------------------------------------------------------

    # Your code here
    return True


# ------------------------------------------------------------
# TEST CASES
# ------------------------------------------------------------

if __name__ == "__main__":

    test_cases = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("", True),
        ("a", True),
        ("aa", True),
        ("ab", False),
        ("0P", False),
        ("No lemon, no melon", True),
        ("Was it a car or a cat I saw?", True),
        ("12321", True),
        ("12345", False),
        (".,", True),
        ("Madam", True),
        ("Python", False),
    ]


# ------------------------------------------------------------
# RUN TESTS
# ------------------------------------------------------------

passed_count = 0
total_count = len(test_cases)

print("=" * 50)
print("VALID PALINDROME - TEST RESULTS")
print("=" * 50)

for s, expected in test_cases:

    result = isPalindrome(s)

    passed = result == expected

    if passed:
        passed_count += 1

    status = "PASS" if passed else "FAIL"

    print(f"Input:    {s!r}")
    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    print(f"Status:   {status}")
    print("-" * 50)

print(f"\nTests passed: {passed_count}/{total_count}")

if passed_count == total_count:
    print("ALL TESTS PASSED!")
else:
    print(
        f"TESTS FAILED: "
        f"{total_count - passed_count} test(s) failed."
    )
