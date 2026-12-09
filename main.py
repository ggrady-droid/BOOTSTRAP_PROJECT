def main():
    log_system = WorkoutLog()

    # Seed with admin
    admin_user = User("admin", "george", "George", 25, 175.0, "Non-binary", is_admin=True)
    log_system.register_user(admin_user)

    print("=== Welcome to the Workout Tracking App ===")
    current_user = None

    while True:
        if current_user is None:
            print("\n--- Main Menu ---")
            print("1. Login")
            print("2. Register New Account")
            print("3. Exit")
            choice = input("Enter choice (1-3): ").strip()

            if choice == "1":
                current_user = handle_login(log_system)
            elif choice == "2":
                handle_registration(log_system)
            elif choice == "3":
                print("\nGoodbye!")
                break
            else:
                print("\nInvalid choice.")
        else:
            print(f"\n--- {current_user.name}'s Dashboard ---")
            print("1. Log a Workout (Default, Custom, or New)")
            print("2. Log an Exercise to Current Session")
            print("3. View History")
            print("4. Search Workout History")
            print("5. View Account Summary")
            print("6. 1RM Calculator")
            print("7. Update Profile Settings")

            if current_user.is_admin:
                print("8. Admin Management Hub")
                print("9. Logout")
                max_c = 9
            else:
                print("8. Logout")
                max_c = 8

            choice = input(f"Enter choice (1-{max_c}): ").strip()
            if choice == "1":
                log_new_workout(current_user)
            elif choice == "2":
                log_exercise_to_active(current_user)
            elif choice == "3":
                view_history(current_user)
            elif choice == "4":
                search_history(current_user)
            elif choice == "5":
                print("\n--- Account & Workout Summary ---")
                print(f"Username: {current_user.username} | Name: {current_user.name} | Age: {current_user.age} | Weight: {current_user.weight} | Gender: {current_user.gender}")
                print(f"Total sessions recorded: {len(current_user.get_workout_history())}")
            elif choice == "6":
                handle_one_rep_max_calculator(current_user)
            elif choice == "7":
                handle_profile_settings(current_user, log_system)
            elif choice == "8":
                if current_user.is_admin:
                    handle_admin_hub(current_user, log_system)
                else:
                    print("\nLogging out...")
                    current_user = None
            elif choice == "9":
                if current_user.is_admin:
                    print("\nLogging out...")
                    current_user = None
                else:
                    print("\nInvalid choice.")
            else:
                print("\nInvalid choice.")

if __name__ == '__main__':
    main()
