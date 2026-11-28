# Traffic
# Traffic Violation Penalty Calculator

## Python Activity Based Learning – Case Study 03

### Student Details

- **Name:** [Enter Your Name]
- **Roll Number:** [Enter Your Roll Number]
- **Branch:** [Enter Your Branch]
- **Section:** [Enter Your Section]
- **Subject:** Python Programming

---

## 1. Problem Statement

Traffic violations such as over-speeding, signal jumping, drunk driving, and driving without a valid licence can create serious road safety problems.

Calculating penalties manually for multiple violations can be time-consuming and may result in errors.

The aim of this project is to develop a Python program that processes multiple traffic violations based on vehicle category, offence type, repeat-offence status, and predefined fine rules. The program calculates individual penalties, determines the total fine, and identifies conditions that require disqualification review.

## 2. Objectives

1. To develop a traffic violation penalty calculator using Python.
2. To accept multiple traffic violations from users.
3. To identify vehicle categories.
4. To calculate fines according to offence types.
5. To apply additional penalties for repeat offences.
6. To calculate the total penalty amount.
7. To identify disqualification review conditions.
8. To display a complete traffic violation report.

## 3. Assumptions

The following fine amounts are assumed for academic purposes.

### Offence-wise Fine Rules

| Offence Type | Basic Fine |
|---|---:|
| Over Speeding | Rs. 1,000 |
| No Helmet | Rs. 500 |
| No Seat Belt | Rs. 500 |
| Signal Jumping | Rs. 1,000 |
| Drunk Driving | Rs. 10,000 |
| Driving Without License | Rs. 5,000 |
| Using Mobile Phone | Rs. 1,000 |

### Vehicle Category Rules

- Two-Wheeler: Basic fine.
- Four-Wheeler: Basic fine.
- Heavy Vehicle: Additional Rs. 500.

### Repeat-Offence Rule

If an offence is repeated, the calculated fine is doubled.

### Disqualification Conditions

The program flags the following cases for authority review:

1. Drunk driving is detected.
2. Three or more violations are recorded.

These are simplified project rules, not actual legal disqualification criteria.

## 4. Algorithm

1. Start the program.
2. Read the number of traffic violations.
3. Initialize the total fine to zero.
4. For each violation:
   - Read the vehicle category.
   - Read the offence type.
   - Read repeat-offence status.
   - Determine the basic fine.
   - Check vehicle category.
   - Add the heavy vehicle surcharge if applicable.
   - Double the fine if it is a repeat offence.
   - Add the calculated fine to the total.
   - Store the offence details.
5. Display all recorded violations.
6. Calculate and display the total penalty.
7. Check disqualification review conditions.
8. Display the final report.
9. Stop the program.

## 5. Pseudocode

```text
START

READ number_of_violations

SET total_fine = 0
CREATE violation_list

FOR each violation:

    READ vehicle_category
    READ offence_type
    READ repeat_status

    DETERMINE basic_fine

    IF vehicle_category is Heavy:
        ADD 500 to fine

    IF repeat_status is yes:
        MULTIPLY fine by 2

    ADD fine to total_fine
    STORE offence_type

END FOR

DISPLAY violation details
DISPLAY total_fine

IF drunk driving is detected:
    DISPLAY disqualification review required

ELSE IF number of violations >= 3:
    DISPLAY disqualification review required

ELSE:
    DISPLAY no automatic disqualification flag

STOP
```

## 6. Flowchart

```text
             START
               |
               v
      Enter Number of Violations
               |
               v
       Enter Vehicle Category
               |
               v
         Enter Offence Type
               |
               v
       Enter Repeat-Offence Status
               |
               v
       Determine Basic Fine
               |
               v
       Is Vehicle Heavy?
          /         \
        Yes          No
         |            |
         v            |
    Add Rs. 500       |
         |            |
         +------------+
               |
               v
       Is Repeat Offence?
          /         \
        Yes          No
         |            |
         v            |
     Double Fine      |
         |            |
         +------------+
               |
               v
       Add Fine to Total
               |
               v
        More Violations?
          /         \
        Yes          No
         |            |
         +------------+
               |
               v
       Check Disqualification
               |
               v
       Display Final Report
               |
               v
              STOP
```

## 7. Python Source Code

The complete source code is available in:

`traffic_penalty.py`

## 8. Test Cases

| Test | Vehicle | Offence | Repeat | Expected Fine |
|---|---|---|---|---:|
| 1 | Two-Wheeler | Over Speeding | No | Rs. 1,000 |
| 2 | Four-Wheeler | No Seat Belt | No | Rs. 500 |
| 3 | Heavy | Signal Jumping | No | Rs. 1,500 |
| 4 | Two-Wheeler | No Helmet | Yes | Rs. 1,000 |
| 5 | Heavy | Drunk Driving | Yes | Rs. 21,000 |
| 6 | Four-Wheeler | Driving Without License | No | Rs. 5,000 |

### Disqualification Test Cases

| Test | Condition | Expected Result |
|---|---|---|
| 1 | Drunk driving detected | Review required |
| 2 | Three violations recorded | Review required |
| 3 | Two ordinary violations | No automatic flag |

## 9. Sample Output

```text
TRAFFIC VIOLATION PENALTY CALCULATOR

Enter number of violations: 3

Violation 1
Vehicle Categories: Two-Wheeler, Four-Wheeler, Heavy
Enter vehicle category: Two-Wheeler

Offence Types:
1. Over Speeding
2. No Helmet
3. No Seat Belt
4. Signal Jumping
5. Drunk Driving
6. Driving Without License
7. Using Mobile Phone

Enter offence choice: 1
Is this a repeat offence? (yes/no): no

Penalty for this violation: Rs. 1000

Violation 2
Enter vehicle category: Heavy
Enter offence choice: 4
Is this a repeat offence? (yes/no): yes

Penalty for this violation: Rs. 3000

Violation 3
Enter vehicle category: Four-Wheeler
Enter offence choice: 2
Is this a repeat offence? (yes/no): no

Penalty for this violation: Rs. 500

========== TRAFFIC VIOLATION REPORT ==========

Total Number of Violations: 3

Violation Details:
- Over Speeding
- Signal Jumping
- No Helmet

Total Fine Amount: Rs. 4500

Disqualification Status: DISQUALIFICATION REQUIRED
The case requires review by the concerned authority.

Penalty calculation completed.
```

## 10. Conclusion

The Traffic Violation Penalty Calculator was successfully developed using Python. It accepts multiple traffic violations, identifies vehicle categories, calculates penalties based on offence types, applies repeat-offence rules, and calculates the total fine amount.

It also identifies conditions that require disqualification review.

This project demonstrates the practical application of Python concepts such as variables, conditional statements, loops, lists, functions, and arithmetic operations.

The program helps simplify penalty calculations and provides a systematic method of recording traffic violations.

---

**End of Case Study 03**
