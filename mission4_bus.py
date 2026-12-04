
total_seats = 40
available_seats = 40
ticket_price = 800

total_tickets_sold = 0
total_income = 0

while True:

    print("\n========== BUS TICKET COUNTER ==========")
    print("Route: Dhaka -> Chittagong")
    print("1. টিকিট কাটুন")
    print("2. বাকি সিট দেখুন")
    print("3. আজকের হিসাব")
    print("4. কাউন্টার বন্ধ করুন")

    choice = input("\nআপনার অপশন দিন: ")

    # Option 1: Buy Ticket
    if choice == "1":

        if available_seats == 0:
            print("\nহাউসফুল! 🎉")
            continue

        quantity = input("কয়টি টিকিট লাগবে? ")

        if not quantity.isdigit() or int(quantity) <= 0:
            print("সঠিক টিকিটের সংখ্যা দিন!")
            continue

        quantity = int(quantity)

        if quantity > available_seats:
            print(f"দুঃখিত, মাত্র {available_seats} টা সিট বাকি")
            continue

        passenger_type = input(
            "যাত্রীর ধরন (সাধারণ/ছাত্র/শিশু): "
        ).lower().strip()

        # Calculate discount
        if passenger_type == "সাধারণ":
            discount = 0

        elif passenger_type == "ছাত্র":
            discount = 20

        elif passenger_type == "শিশু":
            discount = 50

        else:
            print("সঠিক যাত্রীর ধরন দিন!")
            continue

        # Ticket calculation
        subtotal = quantity * ticket_price

        discount_amount = subtotal * discount / 100

        total = subtotal - discount_amount

        # Group discount
        group_discount = 0

        if quantity >= 5:
            group_discount = 100
            total -= group_discount

        # Update records
        available_seats -= quantity
        total_tickets_sold += quantity
        total_income += total

        # Receipt
        print("\n========== TICKET RECEIPT ==========")
        print(f"Route             : Dhaka -> Chittagong")
        print(f"Passenger Type    : {passenger_type}")
        print(f"Total Tickets     : {quantity}")
        print(f"Ticket Price      : {ticket_price} Tk")
        print(f"Subtotal          : {subtotal:.2f} Tk")
        print(f"Passenger Discount: {discount_amount:.2f} Tk")
        print(f"Group Discount    : {group_discount} Tk")
        print("------------------------------------")
        print(f"Total Amount      : {total:.2f} Tk")
        print(f"Available Seats   : {available_seats}")
        print("====================================")

        if available_seats == 0:
            print("\nহাউসফুল! 🎉")

    # Option 2: Available Seats
    elif choice == "2":

        print(f"\nবাকি সিট: {available_seats} টি")

        if available_seats == 0:
            print("হাউসফুল! 🎉")

    # Option 3: Today's Summary
    elif choice == "3":

        print("\n========== TODAY'S SUMMARY ==========")
        print(f"Total Tickets Sold : {total_tickets_sold}")
        print(f"Available Seats    : {available_seats}")
        print(f"Total Income       : {total_income:.2f} Tk")
        print("=====================================")

    # Option 4: Close Counter
    elif choice == "4":

        print("\n========== FINAL REPORT ==========")
        print(f"Total Tickets Sold : {total_tickets_sold}")
        print(f"Available Seats    : {available_seats}")
        print(f"Total Income       : {total_income:.2f} Tk")
        print("=================================")

        print("\nকাউন্টার বন্ধ করা হয়েছে। ধন্যবাদ!")
        break

    # Invalid Option
    else:
        print("সঠিক অপশন দিন")
