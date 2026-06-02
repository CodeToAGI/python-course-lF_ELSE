"""
═══════════════════════════════════════════════════════════════════════════
  CHALLENGE: Smart Age Classifier
  Episode 5 - If / Else Conditions
  CodeToAGI with Mahaz Abbasi
═══════════════════════════════════════════════════════════════════════════

  INSTRUCTIONS:
  ------------
  Build a program that asks the user for their age and classifies them into:
  
  • CHILD    - if age is less than 13
  • TEENAGER - if age is less than 18 (but 13 or older)
  • ADULT    - if age is 18 or older
  
  HOW TO RUN:
  -----------
  python smart_age_classifier.py
"""

# ============================================================================
# SMART AGE CLASSIFIER - MAIN PROGRAM
# ============================================================================

# Step 1: Ask for user's age using input() and convert to int
age = int(input("Enter your age: "))

# Step 2: if age is less than 13 → print "Child"
if age < 13:
    print("Child")

# Step 3: elif age is less than 18 → print "Teenager"
elif age < 18:
    print("Teenager")

# Step 4: else → print "Adult"
else:
    print("Adult")


"""
═══════════════════════════════════════════════════════════════════════════
  EXPECTED OUTPUT EXAMPLES:
  ═══════════════════════════════════════════════════════════════════════════
  
  Example 1:
  Enter your age: 10
  Child
  
  Example 2:
  Enter your age: 15  
  Teenager
  
  Example 3:
  Enter your age: 25
  Adult
  
  ═══════════════════════════════════════════════════════════════════════════
  
  KEY CONCEPTS:
  ═══════════════════════════════════════════════════════════════════════════
  
  • input() - gets user input as string
  • int() - converts string to integer
  • if - checks first condition
  • elif - checks additional condition (else if)
  • else - runs when all conditions are False
  • < - less than comparison operator
  
  ═══════════════════════════════════════════════════════════════════════════
  
  Remember:
  • Indentation (4 spaces) is REQUIRED in Python
  • Colon (:) after if, elif, and else
  • Python checks conditions from top to bottom
  • Stops at the first True condition
  
  Happy Coding! - Mahaz Abbasi | @CodeToAGI
═══════════════════════════════════════════════════════════════════════════
"""
