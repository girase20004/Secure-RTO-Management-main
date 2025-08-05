import qrcode
import datetime
import cv2
import os
import sys
import re

def registration() :
    os.system('cls')
    while True :
        registration_no = input("Enter Registration Number (A123456):- ")
        if len(registration_no) == 7:
            break
        else :
            print("Invalid format.\nPlease enter the Registration number in the specified format.")
            choice = input("Do you want to Re-enter Registration number? (yes/no): ").lower()
            if choice != 'yes':
                exit()
    while True:
        vehicle_no = input("Enter the vehicle number (Format: MH 18 AB 5678): ")
        pattern = re.compile(r'^[A-Z]{2}\s\d{2}\s[A-Z]{2}\s\d{4}$')

        if pattern.match(vehicle_no):
            break
        else:
            print("Invalid format.\nPlease enter the vehicle number in the specified format.")
            choice = input("Do you want to Re-enter vehicle number? (yes/no): ").lower()
            if choice != 'yes':
                exit()
    owner_name = input("Enter Owner Name : ")
    while True :
        contact_no = input("Enter Contact Number (10 Digits) : ")
        if len(contact_no) == 10:
            break
        else :
            print("Invalid format.\nPlease enter the Contact number in the specified format.")
            choice = input("Do you want to Re-enter Contact number? (yes/no): ").lower()
            if choice != 'yes':
                exit()
    while True:
        aadhar_no = input("Enter 12-digit Aadhar Number (12 Digits): ")
        if len(aadhar_no) == 12:
            break
        else :
            print("Invalid format.\nPlease enter the Aadhar number in the specified format.")
            choice = input("Do you want to Re-enter Aadhar number? (yes/no): ").lower()
            if choice != 'yes':
                exit()
    registration_time = datetime.datetime.now()

    data = f"Registration Number : {registration_no}\nVehicle Number : {vehicle_no}\nOwner Name : {owner_name}\nContact number : {contact_no}\nAadhar number : {aadhar_no}\nRegistration Time : {registration_time}"
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(f"{registration_no}.png")
    print("Registration Successfully.")

def check() : 
    os.system('cls')
    num = input("\nEnter the Registration No.:- ")
    d = cv2.QRCodeDetector()

    val, points, straight_qrcode= d.detectAndDecode(cv2.imread(f"{num}.png"))

    if val:
        lines = val.split('\n')
        registration_no = lines[0].split(': ')[1]
        vehicle_no = lines[1].split(': ')[1]
        owner_name = lines[2].split(': ')[1]
        contact_no = lines[3].split(': ')[1]
        aadhar_no = lines[4].split(': ')[1]
        Registration_Time = datetime.datetime.strptime(lines[5].split(': ')[1], "%Y-%m-%d %H:%M:%S.%f")

        os.system('cls')
        print("\n==================================================")
        print("\nRegistration Number :- ", registration_no)
        print("\nVehicle Number :- ", vehicle_no)
        print("\nOwner Name :- ", owner_name)
        print("\nContact Number :- ", contact_no)
        print("\nAadhar Number :- ", aadhar_no)
        print("\nRegistration Date & Time :- ", Registration_Time)
        current_time = datetime.datetime.now()
        duration = current_time - Registration_Time
        print(f"\nDuration of Vehicle Registration :- {duration}")
        print("\n==================================================")

    else:
        print("QR Code not detected or could not be decoded.")
     
def exit() :
    print("\nThank you for Visiting RTOC System\n") 
    sys.exit()
os.system('cls')
print("\n********** Welcome to RTOC System **********")
ch = input("\nPlease Enter your Password = ")  
if ch == 'Officer@123':
    while True :
        os.system('cls')
        print("\n============== RTOC System ==============")    
        print("\n\t1.Registration of Vehicle.") 
        print("\n\t2.Checking Vehicle Details.") 
        print("\n\t3.Exit.") 
        print("\n=========================================")
        ch = input("\nEnter your choice = ")
        if ch == '1':
            while True :
                os.system('cls')
                registration()
                user_input = input("\n\nDo you want to continue Registration System? (yes/no): ")
        
                if user_input.lower() == 'no':
                    break

        elif ch == '2':
            while True :
                os.system('cls')
                check()
                user_input = input("\n\nDo you want to continue Checking Vehicle Details System? (yes/no): ")
        
                if user_input.lower() == 'no':
                    break
        elif ch == '3':
            exit()
        
        else :
            print("Please enter valid choice.")   
        
        user_input = input("\n\nDo you want to continue RTCO System? (yes/no): ")
        
        if user_input.lower() == 'no':
            break
else :
    print("\nPlease Enter Valid Password")        
    
     
        
    