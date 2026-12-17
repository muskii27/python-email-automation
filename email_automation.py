
import re

def is_valid_email(email):
    pattern = r"^[\w.-]+@[\w.-]+\.\w+$"
    return re.match(pattern, email) is not None


def create_email():
    receiver = input("Enter receiver email: ")

    if not is_valid_email(receiver):
        print("Invalid email address!")
        return

    subject = input("Enter email subject: ")
    message = input("Enter your message: ")

    print("\n----- EMAIL PREVIEW -----")
    print("To:", receiver)
    print("Subject:", subject)
    print("Message:", message)
    print("-------------------------")

    confirm = input("Confirm this email? (Y/N): ")

    if confirm.lower() == "y":
        print("Email confirmed! Ready to send.")
    else:
        print("Email cancelled!")


while True:
    print("\n===== EMAIL AUTOMATION =====")
    print("1. Prepare Email")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_email()
    elif choice == "2":
        print("Thank you! Program closed.")
        break
    else:
        print("Invalid choice! Try again.")

