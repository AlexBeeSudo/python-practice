# Lab 3: Patient Intake Form
# Practice: input(), type conversion, math, and f-strings
# Theme: a simple clinic check-in that summarizes patient info and calculates BMI

print('=== Sunny Day Clinic: Patient Check-In ===')
print()

# INPUT: collect patient information
first_name = input('First name: ')
last_name = input('Last name: ')
age = int(input('Age: '))
weight_lbs = float(input('Weight (lbs): '))
height_in = float(input('Height (inches): '))
reason = input('Reason for visit: ')

# PROCESSING: calculate BMI (imperial formula)
bmi = (weight_lbs / (height_in ** 2)) * 703

# OUTPUT: display the intake summary
print()
print('=== Intake Summary ===')
print(f'Patient: {last_name}, {first_name}')
print(f'Age: {age}')
print(f'Weight: {weight_lbs} lbs')
print(f'Height: {height_in} in')
print(f'BMI: {bmi:.1f}')
print(f'Reason for visit: {reason}')
print()
print('Thank you! Please have a seat and a nurse will be with you shortly.')
