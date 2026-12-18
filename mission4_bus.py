
print("Dhaka--->Chittagram")

Fear=800
Seats=40
sold_tickets=0
Total_business=0

while True:
    print("1. Buy Tickets.")
    print("2. Remaining Seats.")
    print("3. Todays Business.")
    print("4. Counter Close.")

    choice=int(input("Enter Option:"))

    if choice ==1:
        
       try:
            boking_seat=int(input("How many seats?:"))
            if boking_seat<=0:
                print("Atlease one seat boking")
                continue

            if boking_seat>Seats:
               print(f"Sorry!! {Seats} seats remaining.")
               continue

            passenger_name=input("Name:")    
            general=int(input("No of General Passenger:"))
            student=int(input("No of Student:"))
            Child=int(input("No of Children:"))
            
            price=Fear*boking_seat
            student_discount=Fear*.2*student
            Child_discount=Fear*.5*Child
            
            if general==5:
                group_discount=100
            else:
                group_discount=0
            
            total=price-student_discount-Child_discount-group_discount
            Total_business=Total_business+total    
            
            Seats=Seats-boking_seat
            sold_tickets=sold_tickets+boking_seat
            
            print(f" Passenger Name:{passenger_name} -- Boking Seats:{boking_seat} -- Total Price:{total}")
        
       except ValueError:
           print("Please valid integer number")
           continue
     
    elif choice==2:
        print(f"Seats Remaining:{Seats}")
        continue
    elif choice==3:
        print(f"Today Tickets Buy:{sold_tickets} \n Total Business:{Total_business} \n Remaining Seats:{Seats}")
    elif choice==4:
        print(f"Today Tickets Buy:{sold_tickets} \n Total Business:{Total_business}")
        print("Thank You for with us.")
        sold_tickets=0
        Total_business=0
        break
    else:
        print("Please type correct option (1-4)")
        continue


