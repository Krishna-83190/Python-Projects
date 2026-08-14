print("=" * 50)
print("   WELCOME TO INDIAN RAILWAY RESERVATION SYSTEM")
print("=" * 50)

ticket_booked = False

passenger_name = ""
mobile_number = ""
source = ""
destination = ""
train = ""
train_number = 0
pnr = 100001
coach_class = ""
number_of_passengers = 0
base_fare = 0
total_fare = 0


while True:

    print("\n========== MAIN MENU ==========")
    print("1. Book Ticket")
    print("2. Fare Enquiry")
    print("3. Cancel Ticket")
    print("4. Exit")

    choice = int(input("Enter Your Choice : "))

    match choice:

        case 1:

            print("\n----- BOOK TICKET -----")

            # Passenger Details
            passenger_name = input("Enter Passenger Name : ")
            mobile_number = input("Enter Mobile Number : ")
            number_of_passengers = int(input("Enter Number of Passengers : "))

            # Aage Journey Details
            while True:
                # Source
                
                print("\nSelect Source Station")
                print("1. Indore")
                print("2. Bhopal")
                print("3. Ujjain")
                print("4. Dewas")

                while True:
                    source_choice = int(input("Enter Your Choice : "))
                
                    match source_choice:
                        case 1:
                            source = "Indore"
                            break
                        case 2:
                            source = "Bhopal"
                            break
                        case 3:
                            source = "Ujjain"
                            break
                        case 4:
                            source = "Dewas"
                            break
                        case _:
                            print("Invalid Choice")
                            print("Please Select Again.")

                # Destination
                print("\nSelect Destination Station")
                print("1. Indore")
                print("2. Bhopal")
                print("3. Ujjain")
                print("4. Dewas")

                while True:
                    destination_choice = int(input("Enter Your Choice : "))

                    match destination_choice:
                        case 1:
                            destination = "Indore"
                            break
                        case 2:
                            destination = "Bhopal"
                            break
                        case 3:
                            destination = "Ujjain"
                            break
                        case 4:
                            destination = "Dewas"
                            break
                        case _:
                            print("Invalid Choice")
                            print("Please Select Again.")
                            

                if source == destination:
                    print("Source And Destination Cannot Be Same!")
                else:
                    break

            # Train Selection
            print("\n========== SELECT TRAIN ==========")
            print("1. Vande Bharat")
            print("2. Intercity Express")
            print("3. Malwa Express") 

                         
            while True:
                train_choice = int(input("Enter Your Choice : "))

                match train_choice:
                    case 1:
                        train = "Vande Bharat"
                        train_number = 20911
                        break

                    case 2:
                        train = "Intercity Express"
                        train_number = 19323
                        break

                    case 3:
                        train = "Malwa Express"
                        train_number = 12919 
                        break
                    case _:
                        print("Invalid Choice")
                        print("Please Select Again.")  

            print("\nTrain Selected Successfully.")
            print("Train :",train)

                # Class Selection
            print("\n========== SELECT CLASS ==========")
            print("1. General")
            print("2. Sleeper")
            print("3. First AC")

            while True:
                class_choice = int(input("Enter Your Choice : "))
                match class_choice:
                    case 1:
                        coach_class = "General"
                        break
                    case 2:
                        coach_class = "Sleeper"
                        break
                    case 3:
                        coach_class = "First AC"
                        break
                    case _:
                        print("Invalid Choice")
                        print("Please Select Again.")

            print("Selected Class :",coach_class)

                # Fare Calculation
                
            if train == "Vande Bharat":
                if coach_class == "general":
                    base_fare = 300
                elif coach_class == "Sleeper":
                    base_fare = 600
                elif coach_class == "First AC":
                    base_fare = 1200
            
            elif train == "Intercity Express":
                if coach_class == "general":
                    base_fare = 200
                elif coach_class == "Sleeper":
                    base_fare = 450
                elif coach_class == "First AC":
                    base_fare = 900                   
            
            elif train == "Malwa Express":
                if coach_class == "general":
                    base_fare = 150
                elif coach_class == "Sleeper":
                    base_fare = 350
                elif coach_class == "First AC":
                    base_fare = 800                   
            print("Base Fare Per Passenger :",base_fare)

            for i in range(1,number_of_passengers + 1):

                print("\nPassenger", i)

                age = int(input("Enter Age : "))

                # Yaha age ke according passenger_fare calculate karna hai
                
                passenger_fare = 0

                if age < 5:
                    passenger_fare = 0
                elif age <= 12:
                    passenger_fare = base_fare * 50//100
                elif age >= 60:
                    passenger_fare = base_fare * 70//100
                else:
                    passenger_fare = base_fare

                total_fare += passenger_fare

                print("Passenger Fare :", passenger_fare)

            print("\n==========================")
            print("Total Fare :", total_fare)
            print("==========================")

                # Booking Confirmation
            print("\n===================================")
            print("       BOOKING SUMMARY")
            print("===================================")

            print("Passenger Name      :", passenger_name)
            print("Mobile Number       :", mobile_number)

            print("From                :", source)
            print("To                  :", destination)

            print("Train               :", train)
            print("Train Number        :", train_number)

            print("Class               :", coach_class)
            print("Passengers          :", number_of_passengers)

            print("Total Fare          : ₹", total_fare)

            print("===================================")

            while True:
                print("\nDo you want to confirm booking?")
                print("1. Yes")
                print("2. No")

                confirm = int(input("Enter Your Choice : "))

                match confirm:

                    case 1:
                        print("\nBooking Confirmed Successfully!")
                        ticket_booked = True

                        # Ticket Printing

                        while True:

                            print("\nDo you want to print your ticket?")
                            print("1. Yes")
                            print("2. No")

                            print_choice = int(input("Enter Your Choice : "))

                            match print_choice:

                                case 1:

                                    # Ticket Print
                                    print("\n========================================")
                                    print("      INDIAN RAILWAY TICKET")
                                    print("========================================")

                                    print("PNR Number        :", pnr)
                                    print("Passenger Name    :", passenger_name)
                                    print("Mobile Number     :", mobile_number)

                                    print("From              :", source)
                                    print("To                :", destination)

                                    print("Train             :", train)
                                    print("Train Number      :", train_number)

                                    print("Class             :", coach_class)
                                    print("Passengers        :", number_of_passengers)

                                    print("Total Fare        : ₹", total_fare)

                                    print("Booking Status    : CONFIRMED")

                                    print("========================================")
                                    print("        HAPPY JOURNEY ")
                                    print("========================================")

                                    pnr += 1
                                    print("\nReturning to Main Menu...")

                                    break

                                case 2:

                                    print("\nReturning to Main Menu...")

                                    break

                                case _:

                                    print("\nInvalid Choice.")

                        break

                    case 2:
                        print("\nBooking Cancelled.")
                        print("Returning to Main Menu...")

                        break

                    case _:

                        print("\nInvalid Choice.")
                        print("Please Select Again.")

        case 2:

            print("\n----- FARE ENQUIRY -----")
   

            # ---------------- TRAIN SELECTION ----------------

            while True:

                print("\nSelect Train")
                print("1. Vande Bharat")
                print("2. Intercity Express")
                print("3. Malwa Express")

                train_choice = int(input("Enter Your Choice : "))

                match train_choice:

                    case 1:
                        train = "Vande Bharat"
                        train_number = 20911
                        break

                    case 2:
                        train = "Intercity Express"
                        train_number = 19323
                        break

                    case 3:
                        train = "Malwa Express"
                        train_number = 12919
                        break

                    case _:
                        print("Invalid Choice. Please Select Again.")

            # ---------------- CLASS SELECTION ----------------

            while True:

                print("\nSelect Class")
                print("1. General")
                print("2. Sleeper")
                print("3. First AC")

                class_choice = int(input("Enter Your Choice : "))

                match class_choice:

                    case 1:
                        coach_class = "General"
                        break

                    case 2:
                        coach_class = "Sleeper"
                        break

                    case 3:
                        coach_class = "First AC"
                        break

                    case _:
                        print("Invalid Choice. Please Select Again.")

            # ---------------- FARE CALCULATION ----------------

            if train == "Vande Bharat":

                if coach_class == "general":
                    base_fare = 300
                elif coach_class == "Sleeper":
                    base_fare = 600
                elif coach_class == "First AC":
                    base_fare = 1200
            
            elif train == "Intercity Express":

                if coach_class == "general":
                    base_fare = 200
                elif coach_class == "Sleeper":
                    base_fare = 450
                elif coach_class == "First AC":
                    base_fare = 900                   
            
            elif train == "Malwa Express":

                if coach_class == "general":
                    base_fare = 150
                elif coach_class == "Sleeper":
                    base_fare = 350
                elif coach_class == "First AC":
                    base_fare = 800         
                              
            print("Base Fare Per Passenger :",base_fare)

            # ---------------- SHOW FARE ----------------

            print("\n==============================")
            print("       FARE ENQUIRY")
            print("==============================")
            print("Train          :", train)
            print("Train Number   :", train_number)
            print("Class          :", coach_class)
            print("Fare           : ₹", base_fare)
            print("==============================")

            input("\nPress Enter to Return to Main Menu...")

        case 3:
            print("\n========== CANCEL TICKET ==========")

            if ticket_booked:
                print("\nCurrent Booking Details")
                print("----------------------------")
                print("Passenger Name :", passenger_name)
                print("Train          :", train)
                print("Train Number   :", train_number)
                print("From           :", source)
                print("To             :", destination)
                print("Class          :", coach_class)
                print("Passengers     :", number_of_passengers)
                print("Total Fare     : ₹", total_fare)
                print("----------------------------")

                while True:
                    print("\nDo you want to cancel your ticket?")
                    print("1. Yes")
                    print("2. No")

                    cancel_choice = int(input("Enter Your Choice : "))

                    match cancel_choice:

                        case 1:

                            ticket_booked = False

                            passenger_name = ""
                            mobile_number = ""
                            source = ""
                            destination = ""
                            train = ""
                            train_number = 0
                            coach_class = ""
                            number_of_passengers = 0
                            base_fare = 0
                            total_fare = 0

                            print("\n==================================")
                            print("Ticket Cancelled Successfully.")
                            print("Returning to Main Menu...")
                            print("==================================")

                            break

                        case 2:
                            print("\nCancellation Aborted.")
                            print("Returning to Main Menu...")

                            break

                        case _:
                            print("\nInvalid Choice.")
                            print("Please Select Again.")

            else:

                print("\nNo Active Booking Found.")

        case 4:

            print("\nAre you sure you want to Exit?")
            print("1. Yes")
            print("2. No")

            exit_choice = int(input("Enter Your Choice : "))

            if exit_choice == 1:
                print("\nThank You for Using Indian Railway Reservation System.")
                break
            elif exit_choice == 2:
                print("Returning to Main Menu...")
            else:
                print("Invalid Choice.")

        case _:

            print("Invalid Choice.")