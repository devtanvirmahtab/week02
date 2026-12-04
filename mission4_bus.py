
total_seats = 40
available_seats = 40
ticket_price = 800

total_tickets_sold = 0
total_collection = 0

while True:

    print('\n========== MAIN MENU ==========')
    print('1. টিকিট কাটুন')
    print('2. বাকি সিট দেখুন')
    print('3. আজকের হিসাব')
    print('4. কাউন্টার বন্ধ করুন')
    print('=' * 30)

    choice = input('আপনার অপশন নির্বাচন করুন: ')

    # -------------------------
    # 1. Buy Ticket
    # -------------------------

    if choice == '1':

        if available_seats == 0:
            print('হাউসফুল!')
            continue

        ticket_input = input('কয়টা টিকিট লাগবে? ')

        if not ticket_input.isdigit():
            print('সঠিক টিকিট সংখ্যা দিন!')
            continue

        ticket_count = int(ticket_input)

        if ticket_count <= 0:
            print('কমপক্ষে ১টি টিকিট কাটতে হবে!')
            continue

        if ticket_count > available_seats:
            print(f'দুঃখিত, মাত্র {available_seats} টা সিট বাকি')
            continue

        passenger_type = input(
            'যাত্রীর ধরন (সাধারণ/ছাত্র/শিশু): '
        ).lower()

        # Discount Calculation

        if passenger_type == 'সাধারণ':
            discount = 0

        elif passenger_type == 'ছাত্র':
            discount = 20

        elif passenger_type == 'শিশু':
            discount = 50

        else:
            print('সঠিক যাত্রীর ধরন নির্বাচন করুন!')
            continue

        # Calculate Ticket Price

        subtotal = ticket_count * ticket_price

        discount_amount = subtotal * discount / 100

        final_price = subtotal - discount_amount

        # Group Discount

        if ticket_count >= 5:
            final_price -= 100

        # Update Seat and Collection

        available_seats -= ticket_count
        total_tickets_sold += ticket_count
        total_collection += final_price

        # Ticket Receipt

        print('\n========== TICKET RECEIPT ==========')

        print('Route           : Dhaka → Chittagong')
        print(f'Ticket Quantity : {ticket_count}')
        print(f'Passenger Type  : {passenger_type}')
        print(f'Ticket Price    : ৳{subtotal:.2f}')
        print(f'Discount        : ৳{discount_amount:.2f}')
        
        if ticket_count >= 5:
            print('Group Discount  : ৳100')

        print(f'Total Payable   : ৳{final_price:.2f}')
        print(f'Remaining Seats : {available_seats}')

        print('=' * 38)

        if available_seats == 0:
            print('হাউসফুল!')

    # -------------------------
    # 2. Available Seats
    # -------------------------

    elif choice == '2':

        print(f'বর্তমানে {available_seats} টি সিট বাকি আছে।')

        if available_seats == 0:
            print('হাউসফুল! ')

    # -------------------------
    # 3. Today's Summary
    # -------------------------

    elif choice == '3':

        print('\n========== TODAY\'S SUMMARY ==========')

        print(f'Total Seats       : {total_seats}')
        print(f'Tickets Sold      : {total_tickets_sold}')
        print(f'Available Seats   : {available_seats}')
        print(f'Total Collection  : ৳{total_collection:.2f}')

        print('=' * 38)

    # -------------------------
    # 4. Close Counter
    # -------------------------

    elif choice == '4':

        print('\n========== FINAL REPORT ==========')

        print(f'Total Tickets Sold : {total_tickets_sold}')
        print(f'Remaining Seats    : {available_seats}')
        print(f'Total Collection   : ৳{total_collection:.2f}')

        print('Counter Closed. Thank You!')

        break

    # -------------------------
    # Invalid Option
    # -------------------------

    else:

        print('সঠিক অপশন দিন!')
        continue
