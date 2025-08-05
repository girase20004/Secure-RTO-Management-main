Secure RTO Management System with QR Code Integration
=====================================================

A Python-based command-line application for vehicle registration and verification, enhanced with password protection and QR code generation.

🔐 1. Login Authentication
---------------------------
- At startup, the system prompts for a password:
  Please Enter your Password = Officer@123
- If the password is correct, the main menu is displayed.
- Otherwise, an invalid password message is shown.

🏠 2. Main Menu
---------------
After successful login, the following options are shown:

1. Registration of Vehicle  
2. Checking Vehicle Details  
3. Exit

✅ 3. Vehicle Registration (registration() function)
----------------------------------------------------
This functionality collects user input and generates a QR code with the provided vehicle and owner details.

✍️ Input Fields:
- Registration Number – must be 7 characters (e.g., A123456)
- Vehicle Number – must follow format like MH 18 AB 5678
- Owner Name
- Contact Number – exactly 10 digits
- Aadhar Number – exactly 12 digits

🕒 Captures:
- Current timestamp as Registration Time

📦 Process:
- Combines all the collected data into a single text block
- Generates a QR code containing the data using the qrcode module
- Saves the QR code as an image (.png) file named after the registration number (e.g., A123456.png)

🔍 4. Check Vehicle Details (check() function)
----------------------------------------------
This functionality reads and verifies vehicle details from the QR code image.

📥 Process:
- User enters the registration number (e.g., A123456)
- The corresponding QR code image (A123456.png) is read using cv2.QRCodeDetector()

🧾 Output:
If valid QR code is detected:
- Extracts and displays:
  - Registration Number
  - Vehicle Number
  - Owner Name
  - Contact Number
  - Aadhar Number
  - Registration Date & Time
- Calculates and shows the Duration since Registration

If invalid:
- Shows: "QR Code not detected or could not be decoded."

❌ 5. Exit
----------
The exit() function displays a thank-you message and safely exits the application:
Thank you for Visiting RTOC System

🔄 6. Loops and Flow
---------------------
- After any operation (registration or checking), the system asks:
  Do you want to continue? (yes/no)
- Managed using while True loops.
- Saying no cleanly exits the system.

⚙️ Modules Used
----------------
| Module     | Purpose                                |
|------------|----------------------------------------|
| qrcode     | Generate QR codes from vehicle data    |
| cv2        | Decode QR codes using OpenCV           |
| datetime   | Timestamp and duration calculations    |
| os         | Clear screen for better UI (cls)       |
| re         | Regex-based input validation           |
| sys        | Exit the program cleanly               |

📌 Summary
-----------
This system provides a basic but secure command-line interface for vehicle registration at an RTO:
- Takes vehicle and owner details
- Stores them in a QR code image
- Allows later retrieval and verification by scanning the QR code

Simple yet effective, this system simulates real-world digital registration and secure verification in a local environment.