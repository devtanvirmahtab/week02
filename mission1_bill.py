total_unit = int(input('Please Enter Unit:'))
total_bill = 0

if total_unit < 0:
    print("ইউনিট মাইনাস হতে পারে না")

else:
    print("\n========================================")
    print("          ELECTRICITY BILL")
    print("========================================")

    if total_unit > 0:
        if total_unit <= 75:
            bill = total_unit * 5
            print(f"১–৭৫ ইউনিট: {total_unit} × 5 = ৳{bill:.2f}")
            total_bill += bill

        else:
            print(f"১–৭৫ ইউনিট: 75 × 5 = ৳{75 * 5:.2f}")
            total_bill += 75 * 5

    if total_unit > 75:
        units = min(total_unit - 75, 125)
        bill = units * 7
        print(f"৭৬–২০০ ইউনিট: {units} × 7 = ৳{bill:.2f}")
        total_bill += bill

    if total_unit > 200:
        units = min(total_unit - 200, 100)
        bill = units * 8
        print(f"২০১–৩০০ ইউনিট: {units} × 8 = ৳{bill:.2f}")
        total_bill += bill

    if total_unit > 300:
        units = total_unit - 300
        bill = units * 10
        print(f"৩০০+ ইউনিট: {units} × 10 = ৳{bill:.2f}")
        total_bill += bill

    demand_charge = 50
    vat = (total_bill + demand_charge) * 0.05
    final_bill = total_bill + demand_charge + vat

    print("----------------------------------------")
    print(f"বিদ্যুৎ খরচ       : ৳{total_bill:.2f}")
    print(f"ডিমান্ড চার্জ     : ৳{demand_charge:.2f}")
    print(f"VAT (5%)          : ৳{vat:.2f}")
    print("----------------------------------------")
    print(f"সর্বমোট বিল       : ৳{final_bill:.2f}")
    print("========================================")
