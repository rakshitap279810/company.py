name=(input("Enter the employee name:"))
wage = float(input("Enter hourly wage: "))
hours = float(input("Enter overtime hours: "))

payment = wage * 1.5 * hours

print("Employee name:",name)
print("Hourly Wage:", wage)
print("Overtime Hours:", hours)
print("Total Overtime Payment:", payment)