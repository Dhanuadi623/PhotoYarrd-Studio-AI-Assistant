customer_name = input("Enter your name: ")

print(f"\nWelcome to Photoyarrd Studio, {customer_name}!")


while True:

    print("\nChoose a service:")
    print("1. Wedding Shoot")
    print("2. Pre Wedding")
    print("3. Birthday Shoot")
    print("4. Contact")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\n💍 Wedding Package")
        print("Price starts from ₹45,000")

    elif choice == "2":

        print("\n🎥 Pre Wedding Shoot")
        print("Price starts from ₹15,000")

    elif choice == "3":

        print("\n🎂 Birthday Shoot")
        print("Price starts from ₹10,000")

    elif choice == "4":

        print("\n📞 Contact Photoyarrd Studio")
        print("Instagram: @photoyarrd")

    elif choice == "5":

        print("\nThank you for visiting Photoyarrd Studio!")
        break

    else:

        print("\n❌ Invalid Choice")