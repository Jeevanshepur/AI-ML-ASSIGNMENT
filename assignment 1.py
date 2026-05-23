correct_password = "Admin@123"
max_attempts = 3

def login():
    attempts = 0
    
    while attempts < max_attempts:
        print("\n--- Password Login ---")
        password = input("Enter password: ")
        
        if password == correct_password:
            print("Access Granted!")
            return
        else:
            attempts += 1
            print(f"Wrong password! Attempts left: ,{max_attempts - attempts}")
    
    print("Access Denied! Too many attempts.")

login()