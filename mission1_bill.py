total_unit = int(input('Please Enter Number of Unit:'))
total_bill = 0

if total_unit < 0:
    print("Units cannot be less than zero")

else:
    print("\n========================================")
    print("          ELECTRICITY BILL")
    print("========================================")

    if total_unit > 0:
        if total_unit <= 75:
            bill = total_unit * 5
            print(f"1–75 Unit: {total_unit} × 5 = ৳{bill:.2f}")
            total_bill += bill
 
        else:
            print(f"1–75 Unit: 75 × 5 = ৳{75 * 5:.2f}")
            total_bill += 75 * 5

    if total_unit > 75:
        units = min(total_unit - 75, 125)
        bill = units * 7
        print(f"75–200 Unit: {units} × 7 = ৳{bill:.2f}")
        total_bill += bill

    if total_unit > 200:
        units = min(total_unit - 200, 100)
        bill = units * 8
        print(f"201–300 Unit: {units} × 8 = ৳{bill:.2f}")
        total_bill += bill

    if total_unit > 300:
        units = total_unit - 300
        bill = units * 10
        print(f"300+ Unit: {units} × 10 = ৳{bill:.2f}")
        total_bill += bill

    demand_charge = 50
    vat = (total_bill + demand_charge) * 0.05
    final_bill = total_bill + demand_charge + vat

    print("----------------------------------------")
    print(f"Electricity cost    : ৳{total_bill:.2f}")
    print(f"Demand Charge   : ৳{demand_charge:.2f}")
    print(f"VAT (5%)          : ৳{vat:.2f}")
    print("----------------------------------------")
    print(f"Total Bill      : ৳{final_bill:.2f}")
    print("========================================")
