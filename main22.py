def shutdown():
    choice = input("Do you want to shut down? (Yes/No): ").strip().lower()

    if choice == "yes":
        print("Shutting down.....................")
    elif choice == "no":
        print("Abort shut down.")
    else:
        print("Sorry.")

shutdown()