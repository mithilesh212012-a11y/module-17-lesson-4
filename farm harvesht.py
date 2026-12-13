feild1 = 78
feild2 = 65
feild3 = 143
feild4 = 45
feild5 = 111

total = feild1 + feild2 + feild3 + feild4 + feild5
average = total / 5
print("Total harvest   :", total, "kg")
print("Average per feild :", average,"kg")
price_per_kg = 30
earning = total * price_per_kg
print("total earnings  :Rs.",earning)
bags  =total //25
leftover =total%25

print("Full bags packed  :", bags)
print("Leftover grain    :", leftover,"kg")

last_year = 500
print("Better than last year?  :",total > last_year)
print("Same as last year?  :",total == last_year)
print("At least as good?   :", total >- last_year)

total += 30
print("After bonus crop  :", total,"kg")

total -= 15
print("After seed resrve :", total, "kg")

bags = total // 25
print("Final bags packed  :", bags)