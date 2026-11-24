#ATM SİMULATOR

while True:
 try:
   password = int (input("Enter your password: "))
   break
 except ValueError:
   print("Password is wrong. Try again!")
# Eğer bu sistem girişte full klavye barındırsaydı isteğe göre koşulu çoğaltabilirdik.
# örn: eksi/artı ile başlayamaz, en az 1 rakam/karakter/uppercase gibi gibi.
# ATMde o koşullara ihtiyaç duymasak ta fikrimi göstermek için sadece bir koşul ekledim.
balance = 1000

while True:
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    try:
        choice = int(input("Select Transaction: "))
    except ValueError:
       print("Invalid choice.")
       continue

    if choice == 1:
        print(f"Your Balance is: {balance} $")
    elif choice == 2:
        try:
            deposit = int(input("Enter the amount of money you will deposit: "))
        except ValueError:
            print("Invalid amount.")
            continue

        if deposit > 20:
            print(f"{deposit} $ deposited.")
            balance += deposit
        else:
            print("It can't be deposited. Try again!")
        print(f"Current balance: {balance} $")
    elif choice == 3:
        try:
            print(f"Current balance: {balance} $.")
            withdraw = int(input("Enter the amount of money you will withdraw: "))
        except ValueError:
            print("Invalid amount.")
            continue

        if withdraw > 0 and withdraw <= balance:
            balance -= withdraw
            print(f"New balance: {balance} $.")
        else:
            print("Insufficient funds or invalid amount.")
            print(f"Current balance: {balance} $.")
    elif choice == 4:
        break
    else:
        print("Invalid choice.")
    response = input("Do you want another transaction?: ")
    if response == "yes":
        continue
    elif response == "no":
       break
     #Bu kısımda "evet","hayır" dışında cevap alma durumu(örn sayı ya da başka metin )için koşul yapılabilir,
     #ama gerçek ATMlerde buna ihtiyaç yok.
print("Thank you for using our ATM.")


  
 
 



