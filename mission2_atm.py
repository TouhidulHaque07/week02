
print("Welcome ATM")

isAtmStart=True
wrongPinCount=0
Acc_balance=25000
isAuthenticate=False

while isAtmStart:
    
    if wrongPinCount<3:
        pin=int(input("Please Enter PIN:"))

        if pin==1234:
            isAuthenticate=True
            break
        else:
            wrongPinCount=wrongPinCount+1
            continue
    else:
        print("Sorry!!!  Your Card is Locked.")
        break

while isAuthenticate:

    withdraw=int(input("Please Enter Amount:"))

    if withdraw <= 20000:
            
        if  withdraw<=0 or withdraw % 500 ==0:
            
            if withdraw  > Acc_balance :
                print("Sorry !! Insufficient Balance") 
                continue  
            
            tk1000count = withdraw // 1000
            tk500count=(withdraw % 1000)//500

            Acc_balance = Acc_balance - withdraw

            print("Your withdraw Amount:", withdraw)
            print(f"One Thousand: {tk1000count} \n Five Hundred: {tk500count} \n Your Balance: {Acc_balance}")

            againWithdraw=input("Do you want any transaction (Y/N):")

            if Acc_balance==0:
                print("Sorry!! Your Balance is 0")
                break

            if againWithdraw =="Y":
                continue
            else:
                break
           
               
        else:
            print("Amount Must be 500 Multiplacation.")

    else:
        print("Amount maximum 20000 per transaction")



    