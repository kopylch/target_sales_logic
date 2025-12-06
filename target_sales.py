target_sales = float(input("income: "))

if target_sales >= 50000:
    salary = 375 + (0.16 * target_sales)

elif target_sales >= 40000:
    salary = 350 + (0.14 * target_sales)

elif target_sales >= 30000:
    salary = 325 + (0.12 * target_sales)

elif target_sales >= 20000:
    salary = 300 + (0.9 * target_sales)

elif target_sales >= 10000:
    salary = 250 + (0.9 * target_sales)

else:
    salary = 200 + (0.5 * target_sales)

print(salary)
