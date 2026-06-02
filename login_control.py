import time

correct_password = "admin123"
max_attempts = 3

for attempt in range(max_attempts):
    password = input("Enter Password: ")

    if password == correct_password:
        print("Login Successful")
        break
    else:
        remaining = max_attempts - attempt - 1
        print(f"Incorrect Password. Attempts left: {remaining}")

else:
    print("Too many failed attempts!")
    print("Access restricted for 10 seconds...")
    time.sleep(10)
    print("Please try again later.")
