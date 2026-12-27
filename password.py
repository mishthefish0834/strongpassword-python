charactercount = 12
checkforuppercase = False
checkforlowercase = False
checkforspecial = False
checkfordigit = False

username = input("Enter your username: ")
commonkeywords = ["123", "password", "1234", "4", "1", "2", "3", "@"]

password = input("Enter your password: ")
confirmpassword = input("Enter confirmed password: ")

if password != confirmpassword:
    print("Passwords don't match.")
    isstrong = False
else:
    for ch in password:
        if ch.isupper():
            checkforuppercase = True
        elif ch.islower():
            checkforlowercase = True
        elif ch.isdigit():
            checkfordigit = True
        else:
            checkforspecial = True

    has_min_length = len(password) >= charactercount
    has_all_types = (
        checkforuppercase
        and checkforlowercase
        and checkfordigit
        and checkforspecial
    )
    has_common_keyword = any(
        word.lower() in password.lower() for word in commonkeywords
    )
    contains_username = bool(username) and (
        username.lower() in password.lower()
    )

    isstrong = (
        has_min_length
        and has_all_types
        and not has_common_keyword
        and not contains_username
    )

if isstrong:
    print("Strong password!")
else:
    print("Weak password.")