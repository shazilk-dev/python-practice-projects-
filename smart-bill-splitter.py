
print("=" * 40)
title = "BILL SPLIT CALCULATOR"
print(title.center(40))
print("=" * 40)

# step 1 : Taking inputs

original_bill = float(input("Enter total bill amount: "))
tax_percentage = float(input("Enter tax percentage: "))
tip_percentage = float(input("Enter tip percentage: "))
number_of_persons = int(input("How many people: "))

# step 2 : percentage calculations
tax_amount = tax_percentage/original_bill * 100
tip_amount = tip_percentage/original_bill * 100


total_amount = original_bill + tax_amount + tip_amount

# step 4 : dividing the bill 

pay_per_person = total_amount/number_of_persons

print("\n")
print("=" * 40)
title_2 = "CALCULATION BREAKDOWN"
print(title_2.center(40))
print("=" * 40)
print(f"Original Bill: \t\t\t\t${original_bill:.2f}")
print(f"Tax ({tax_percentage}%):  \t\t\t\t ${tax_amount:.2f} ")
print(f"Tip ({tip_percentage}%): \t\t\t\t ${tip_amount:.2f}")
print("-"*50)
print(f"Total Amount: \t\t\t\t ${total_amount:.2f}")
print(f"Number of People: \t\t\t{number_of_persons}")
print("-"*50)
print(f"Each person pays: \t\t\t {pay_per_person:.2f}")
print("="*50)