password =input("Enter your password: ")

has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
special_chars ="!@#$%^&*()_+-="
has_special = any(c in special_chars for c in password)
is_long =len(password) >=8


if has_upper and has_lower and has_digit and has_special and is_long:
    print("Strong Password ")

else:
    print("Weak password ")    


    missing = []
    if not has_upper:
        missing.append("uppercase letter")

    if not has_lower:
        missing.append("lowercase letter")

    if not has_digit:
        missing.append(" digit")

    if not has_special:
        missing.append("special character")

    if not is_long:
        missing.append("8 Characters long") 
        
    if missing:
        print("Missing:", ", ".join(missing))
        
                       