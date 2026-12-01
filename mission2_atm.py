pin_number = 1234
try_pin_count = 3
is_login_success = False

try_withdraw_count = 3
total_reserved_amount = 20000

print('Welcome to our Tanvir ATM')
print("==========================") 


while try_pin_count>0:
    input_pin_number = int(input('Enter your Pin Number: '))
    if pin_number == input_pin_number:
        print('Login Success')
        print(f'Your Current Account Balance = {total_reserved_amount}')
        is_login_success = True
        break 
    else:
        print('Wrong pin number!')
        print('Please Enter right pin number!')
    try_pin_count -= 1
    if try_pin_count == 1:
        print('If enter wrong pin, your account will be lock.')
else:
    print('Your Account Lock')



if is_login_success:
    while try_withdraw_count > 0:
        amount = int(input('Enter Withdrawl amount: '))
        if amount < 1: 
            print('Withdral amount will not be 0')
            print('Try again later \nThank you.')
            break
        else:
            if total_reserved_amount >= amount:
                if amount % 500 == 0:
                    total_reserved_amount -= amount
                    print('Balance Withdrawl successfully ',amount)
                    print(f'Total reserved amount {total_reserved_amount}')
                    if amount == 0:
                        print(f'Thank you.')
                        break
                    else:
                        secondTry = input('আরেকটা লেনদেন করবেন? (y/n) ')
                    if secondTry == 'y':
                        try_withdraw_count = 3
                    else:
                        break
                else:
                    print('৳500-এর গুণিতক দিন')
            else:
                print('Insufficient balance.')
                if total_reserved_amount == 20000:
                    print('একবারে সর্বোচ্চ ৳20,000')
                if try_withdraw_count == 1:
                    print('Try again later \nThank you.')
        
            try_withdraw_count -=1
       
   
