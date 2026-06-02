# CodeToAGI - Episode 5 Challenge
## Smart Age Classifier | If / Else Conditions

### 🎯 Challenge Description
Build a program that asks the user for their age and classifies them into three categories:
- **CHILD** - age less than 13
- **TEENAGER** - age less than 18 (13-17)
- **ADULT** - age 18 or older

### 📝 Code (4 Steps Only)
```python
# Step 1: Get user input
age = int(input("Enter your age: "))

# Step 2: Check if child
if age < 13:
    print("Child")

# Step 3: Check if teenager
elif age < 18:
    print("Teenager")

# Step 4: Otherwise adult
else:
    print("Adult")
