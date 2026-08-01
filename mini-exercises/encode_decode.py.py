shift = 1

while True:
    choice = input("Encode or Decode ?").lower()

    code = input("Enter your text :")

    result = ""

    if choice == "encode":
        for ch in code:
            result += chr(ord(ch) + shift)

        print("result :", result)

    elif choice == "decode":
        for ch in code:
            result += chr(ord(ch) - shift)

        print("result :", result)

    else:
        print("Invalid Input!!!!")