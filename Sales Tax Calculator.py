print("--Sales Tax Calculator--")
while True:
    try:
        amount = float(input("Enter the amount = "))
        sales_tax_rate = 0.18
        if amount>=0:
            sales_tax = amount*sales_tax_rate
            total = amount + sales_tax
            print(f"Rate of Sales Tax = {sales_tax_rate:.0%}")
            print(f"Sales Tax = Rs. {sales_tax:,.0f}/-")
            print(f"Total Amount = Rs. {total:,.0f}/-")
            break
        else:
            print("You have entered a negative number. Please enter a number equal to or greater than zero.")
            continue
    except:
        if ValueError:
            print("You have entered an invalid value. Please enter numeric value.")
            continue
    #Program ended.