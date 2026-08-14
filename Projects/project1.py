print("=" * 40)
print("        WELCOME TO KP BANK")
print("=" * 40)

account_created = False
name = ""
age = 0
pin = ""
balance = 0

while True:

    print("\n========== MAIN MENU ==========")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:

            if account_created:
                print("\nAccount already exists.")
            else:

                print("\n----- Create Account -----")

                name = input("Enter Your Name: ")
                age = int(input("Enter Your Age: "))

                if age < 18:
                    print("Sorry! You must be 18+ to create an account.")

                else:

                    pin = input("Create 4 Digit PIN: ")

                    if len(pin) != 4:
                        print("PIN must contain exactly 4 digits.")

                    else:

                        balance = float(input("Enter Initial Deposit (Minimum 500): "))

                        if balance < 500:
                            print("Minimum Deposit should be 500.")

                        else:

                            account_created = True

                            print("\nAccount Created Successfully!")
                            print("Welcome,",name)

        case 2:

            if account_created == False:
                print("\nPlease create an account first.")

            else:

                attempts = 3

                while attempts > 0:

                    entered_pin = input("Enter PIN: ")

                    if entered_pin == pin:

                        print("\nLogin Successful!")
                        print("Welcome", name)

                        # Dashboard 
                        dashboard = True

                        while dashboard:

                            print("\n========== DASHBOARD ==========")
                            print("Welcome,", name)
                            print("Current Balance :", balance)

                            print("\n1. Check Balance")
                            print("2. Deposit Money")
                            print("3. Withdraw Money")
                            print("4. Transfer Money")
                            print("5. Change PIN")
                            print("6. Loan Eligibility")
                            print("7. Logout")

                            option = int(input("Enter your choice : "))

                            match option:

                                # Check Balance
                                case 1:
                                    print("\nCurrent Balance :", balance)

                                # Deposit
                                case 2:
                                    amount = float(input("Enter Deposit Amount : "))

                                    if amount > 0:

                                        balance += amount

                                        print("\nDeposit Successful.")
                                        print("Updated Balance :", balance)

                                        print("\nDo you want a receipt?")
                                        print("1. Yes")
                                        print("2. No")

                                        receipt = int(input("Enter your choice : "))

                                        if receipt == 1:

                                            print("\n----- RECEIPT -----")
                                            print("Transaction : Deposit")
                                            print("Amount :", amount)
                                            print("Balance :", balance)
                                            print("Status : SUCCESS")

                                        elif receipt == 2:

                                            print("Returning to Dashboard...")

                                        else:

                                            print("Invalid Choice.")
                                            print("Returning to Dashboard...")

                                    else:

                                        print("Invalid Amount.")

                                # Withdraw
                                case 3:
                                    amount = float(input("Enter Withdraw Amount : "))

                                    if amount <= balance and amount > 0:

                                        balance -= amount

                                        print("Withdrawal Successful.")
                                        print("Remaining Balance :", balance)

                                        print("\nDo you want a receipt?")
                                        print("1. Yes")
                                        print("2. No")

                                        receipt = int(input("Enter your choice : "))

                                        if receipt == 1:

                                            print("\n----- RECEIPT -----")
                                            print("Transaction : Withdraw")
                                            print("Amount :", amount)
                                            print("Balance :", balance)
                                            print("Status : SUCCESS")

                                        elif receipt == 2:

                                            print("Returning to Dashboard...")

                                        else:

                                            print("Invalid Choice.")
                                            print("Returning to Dashboard...")

                                    else:

                                        print("Insufficient Balance or Invalid Amount.")

                                # Transfer
                                case 4:
                                    receiver = input("Enter Receiver Name : ")
                                    amount = float(input("Enter Transfer Amount : "))

                                    if amount <= balance and amount > 0:

                                        balance -= amount

                                        print("Transfer Successful.")
                                        print("Transferred To :", receiver)
                                        print("Remaining Balance :", balance)

                                        print("\nDo you want a receipt?")
                                        print("1. Yes")
                                        print("2. No")

                                        receipt = int(input("Enter your choice : "))

                                        if receipt == 1:

                                            print("\n----- RECEIPT -----")
                                            print("Receiver :", receiver)
                                            print("Transaction : Transfer")
                                            print("Amount :", amount)
                                            print("Balance :", balance)
                                            print("Status : SUCCESS")

                                        elif receipt == 2:

                                            print("Returning to Dashboard...")

                                        else:

                                            print("Invalid Choice.")
                                            print("Returning to Dashboard...")

                                    else:

                                        print("Insufficient Balance or Invalid Amount.")                                      

                                # Change PIN
                                case 5:
                                    old_pin = input("Enter Old PIN : ")
                                    if old_pin == pin:

                                        new_pin = input("Enter New PIN : ")
                                        confirm_new = input("Cconfirm New PIN : ")

                                        if len(new_pin) == 4 and new_pin.isdigit():
                                            if new_pin == confirm_new:
                                                pin = new_pin
                                                print("PIN Changed Successfully.")
                                            
                                            else:
                                                print("PINs do not match.")

                                            
                                        else:

                                            print("PIN must contain exactly 4 digits.")

                                    else:

                                        print("Incorrect Old PIN.")

                                # Check Loan Eligibility
                                case 6:
                                    m_salary = float(input("Enter Monthly Salary: "))
                                    
                                    if m_salary < 30000:
                                        print("Not Eligible For Loan")

                                    elif m_salary >=30000 and m_salary <= 49999:
                                        print("Eligible For Loan")
                                        print("Loan : 5 Lakh")

                                    elif m_salary >=50000 and m_salary <= 99999:
                                        print("Eligible For Loan")
                                        print("Loan : 10 Lakh")

                                    elif m_salary >=100000:
                                        print("Eligible For Loan")
                                        print("Loan : 20 Lakh")

                                # Logout
                                case 7:
                                    print("Logged Out Successfully.")
                                    dashboard = False

                                case _:

                                    print("Invalid Choice.")

                        break

                    else:

                        attempts -= 1

                        if attempts > 0:
                            print("Wrong PIN!")
                            print("Attempts Left:", attempts)

                        else:
                            print("Account Locked!")

        case 3:

            print("\nAre you sure you want to Exit?")
            print("1. Yes")
            print("2. No")

            exit_choice = int(input("Enter your choice:"))
            if exit_choice == 1:
                print("\nThank You For Banking With Us ")
                print("Visit Again!")
                break

            elif exit_choice == 2:
                print("\nReturning to Main Menu...")

            else:
                print("Invalid Choice.")          

        case _:

            print("Invalid Choice.")