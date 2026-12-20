amount = float(input("Enter order amount: "))
member = input("Are you a member? (yes/no): ")
member = member.lower()
if amount < 0 or amount > 100000:
    print("Invalid Order Amount")
else:
    if amount >= 5000:
        discount = 15
    elif amount >= 2000 and member == "yes":
        discount = 10
    else:
        discount = 0
    discount_amount = amount * discount / 100
    final_amount = amount - discount_amount
    print("Original Amount:", amount)
    print("Discount:", discount, "%")
    print("Discount Amount:", discount_amount)
    print("Final Payable Amount:", final_amount)
