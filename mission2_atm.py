pin_number = 1234
try_pin_count = 3
is_login_success = False

total_reserved_amount = 25000
max_withdraw_amount = 20000

print('Welcome to our Tanvir ATM')
print("==========================")

while try_pin_count > 0:

    input_pin_number = int(input('Enter your Pin Number: '))

    if pin_number == input_pin_number:
        print('\nLogin Success!')
        print(f'Your Current Account Balance = ৳{total_reserved_amount}')
        is_login_success = True
        break

    else:
        try_pin_count -= 1
        print('Wrong PIN Number!')

        if try_pin_count > 0:
            print(f'You have {try_pin_count} attempts left.')

else:
    print('আপনার কার্ড আটকে গেছে 🔒')


if is_login_success:

    while True:

        amount = int(input('\nEnter Withdrawal Amount: '))
        if amount == 0:
            print('Transaction Cancelled.')
            break

        elif amount < 0:
            print('Invalid Amount! Try again.')
            continue

    
        elif amount > max_withdraw_amount:
            print('একবারে সর্বোচ্চ ৳20,000')
            continue

    
        elif amount % 500 != 0:
            print('৳500-এর গুণিতক দিন')
            continue


        elif amount > total_reserved_amount:
            print('Insufficient Balance!')
            continue

        else:
            total_reserved_amount -= amount
            thousand_notes = amount // 1000
            five_hundred_notes = (amount % 1000) // 500

            print('\n========== ATM RECEIPT ==========')
            print(f'Withdraw Amount       : ৳{amount}')
            print(f'৳1000 Notes           : {thousand_notes} টি')
            print(f'৳500 Notes            : {five_hundred_notes} টি')
            print(f'Remaining Balance     : ৳{total_reserved_amount}')
            print('=================================')

        secondTry = input('\nআরেকটা লেনদেন করবেন? (y/n): ').lower()

        if secondTry == 'y':
            continue

        else:
            print('\nThank you for using Tanvir ATM.')
            break
