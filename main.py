
# Traffic Violation Penalty Calculator

# Function to calculate penalty
def calculate_penalty(vehicle, offence, repeat):
    fine = 0

    # Fine rules based on offence
    if offence == "Over Speeding":
        fine = 1000
    elif offence == "No Helmet":
        fine = 500
    elif offence == "No Seat Belt":
        fine = 500
    elif offence == "Signal Jumping":
        fine = 1000
    elif offence == "Drunk Driving":
        fine = 10000
    elif offence == "Driving Without License":
        fine = 5000
    elif offence == "Using Mobile Phone":
        fine = 1000
    else:
        return -1

    # Vehicle category adjustment
    if vehicle == "Heavy":
        fine = fine + 500

    # Repeat offence penalty
    if repeat == "yes":
        fine = fine * 2

    return fine


# Function to check disqualification
def check_disqualification(offences):
    for offence in offences:
        if offence == "Drunk Driving":
            return True

    if len(offences) >= 3:
        return True

    return False


# Main program
print("TRAFFIC VIOLATION PENALTY CALCULATOR")

total_fine = 0
violation_list = []

number = int(input("Enter number of violations: "))

for i in range(number):

    print("\nViolation", i + 1)

    print("Vehicle Categories: Two-Wheeler, Four-Wheeler, Heavy")

    vehicle = input("Enter vehicle category: ").strip().title()

    print("\nOffence Types:")
    print("1. Over Speeding")
    print("2. No Helmet")
    print("3. No Seat Belt")
    print("4. Signal Jumping")
    print("5. Drunk Driving")
    print("6. Driving Without License")
    print("7. Using Mobile Phone")

    offence_choice = int(input("Enter offence choice: "))

    if offence_choice == 1:
        offence = "Over Speeding"
    elif offence_choice == 2:
        offence = "No Helmet"
    elif offence_choice == 3:
        offence = "No Seat Belt"
    elif offence_choice == 4:
        offence = "Signal Jumping"
    elif offence_choice == 5:
        offence = "Drunk Driving"
    elif offence_choice == 6:
        offence = "Driving Without License"
    elif offence_choice == 7:
        offence = "Using Mobile Phone"
    else:
        print("Invalid offence choice.")
        continue

    repeat = input("Is this a repeat offence? (yes/no): ").strip().lower()

    if repeat != "yes" and repeat != "no":
        print("Invalid repeat-offence status.")
        continue

    fine = calculate_penalty(vehicle, offence, repeat)

    if fine == -1:
        print("Invalid vehicle category.")
        continue

    print("Penalty for this violation: Rs.", fine)

    total_fine = total_fine + fine
    violation_list.append(offence)


# Display final report
print("\n========== TRAFFIC VIOLATION REPORT ==========")

print("Total Number of Violations:", len(violation_list))

print("\nViolation Details:")

for offence in violation_list:
    print("-", offence)

print("\nTotal Fine Amount: Rs.", total_fine)

# Check disqualification
if check_disqualification(violation_list):
    print("Disqualification Status: DISQUALIFICATION REQUIRED")
    print("The case requires review by the concerned authority.")
else:
    print("Disqualification Status: NO AUTOMATIC DISQUALIFICATION FLAG")

print("\nPenalty calculation completed.")
