# AI Smart QR Code Generator
# This program detects whether the input is a Website, Email, Phone number, or Text
# and then generates a QR code for it.

import qrcode
import re
from datetime import datetime


# Function to detect the type of input
def detect_input_type(user_input):

    # Detect Website URL
    if user_input.startswith("http://") or user_input.startswith("https://"):
        return "Website"

    # Detect Email
    elif re.match(r"[^@]+@[^@]+\.[^@]+", user_input):
        return "Email"

    # Detect Phone Number
    elif user_input.isdigit():
        return "Phone"

    # Otherwise treat as Text
    else:
        return "Text"


# Function to generate QR code
def generate_qr(data):

    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=5
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    filename = "smart_qr_output.png"
    img.save(filename)

    print("QR Code generated successfully!")
    print("Saved as:", filename)


# Function to save history
def save_history(user_input, data_type):

    with open("qr_history.txt", "a") as file:
        file.write(f"{datetime.now()} | {data_type} | {user_input}\n")


# Main function
def main():

    print("================================")
    print(" AI Smart QR Code Generator ")
    print("================================")
    print("Enter Website URL, Email, Phone number, or Text")

    user_input = input("Enter your data: ")

    # Detect input type
    data_type = detect_input_type(user_input)

    print("Detected Type:", data_type)

    # Generate QR code
    generate_qr(user_input)

    # Save history
    save_history(user_input, data_type)

    print("History saved in qr_history.txt")


# Run the program
if __name__ == "__main__":
    main()