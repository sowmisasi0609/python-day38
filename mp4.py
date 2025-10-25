strong_passwords = frozenset({"P@ssw0rd123", "Secure#456", "Python$789"})

def check_password(password):
    if password in strong_passwords:
        print("✅ Strong Password!")
    else:
        print("❌ Weak Password! Consider using one of these:")
        print(strong_passwords)
def suggest_passwords():
    additional_passwords = {"Safe@111", "Strong$222"}
    new_suggestions = strong_passwords.union(additional_passwords)  # Join sets
    print("\n Suggested Strong Passwords:")
    print(new_suggestions)

check_password("P@ssw0rd123")  
check_password("weakpass")     
suggest_passwords()
