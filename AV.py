#Step 1: Get input
char = input("Enter a single character: ")
#Step 2: Validate input
if len(char) != 1:
    print("Please enter exactly one character.")
else:
    #Step 3
    ascii_val =ord(char)
    #Display results
    print(f"Character: {char}")
    print(f"ASCII Value: {ascii_val}")
    #Step 4: Identify character type
    if ascii_val >= 65 and ascii_val <= 90:
        print("Type: Uppercase Letter")
    elif ascii_val >= 97 and ascii_val <= 122:
        print("Type: Lowercase Letter")
    elif ascii_val >= 48 and ascii_val <= 57:
        print("Type: Digit")
    elif ascii_val == 32:
        print("Type: Space")
    else:
        print("Type: Special Character")