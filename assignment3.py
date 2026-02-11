gross_salary=float(input("Enter your gross salary"))


if gross_salary<5999:
    print("Your monthly contribution is 150.00")

elif gross_salary>=6000 and gross_salary<8000:
    print("Your monthly contribution is 300.00")

elif gross_salary>=8000 and gross_salary<12000:
    print("Your monthly contribution is 400.00")

elif gross_salary>=12000 and gross_salary<15000:
    print("Your monthly contribution is 500.00")

elif gross_salary>=15000 and gross_salary<20000:
    print("Your monthly contribution is 600.00")

elif gross_salary>=20000 and gross_salary<25000:
    print("Your monthly contribution is 750.00")

elif gross_salary>=25000 and gross_salary<30000:
    print("Your monthly contribution is 850.00")

elif gross_salary>=30000 and gross_salary<50000:
    print("Your monthly contribution is 1000.00")

elif gross_salary>=50000 and gross_salary<100000:
    print("Your monthly contribution is 1500.00")

elif gross_salary>100000:
    print("Your monthly contribution is 2000.00")

else:
    print("Did not contribute")

