
from datetime import datetime


logins = []


def add_login():
    username = input("Enter username: ")
    login_time = input("Enter login time (YYYY-MM-DD HH:MM): ")

    try:
        login_time = datetime.strptime(
            login_time, "%Y-%m-%d %H:%M"
        )

        logins.append({
            "username": username,
            "login_time": login_time
        })

        print("Login record added successfully!")

    except ValueError:
        print("Invalid date format!")


def get_daily_logins(date):
    return [
        login for login in logins
        if login["login_time"].date() == date
    ]


def show_user_login_counts():
    date_input = input("Enter date (YYYY-MM-DD): ")

    try:
        date = datetime.strptime(
            date_input, "%Y-%m-%d"
        ).date()
    except ValueError:
        print("Invalid date format!")
        return

    daily_logins = get_daily_logins(date)

    if not daily_logins:
        print("No login records found.")
        return

    user_counts = {}

    for login in daily_logins:
        username = login["username"]

        user_counts[username] = user_counts.get(username, 0) + 1

    print("\n--- Daily Login Counts ---")

    for username, count in user_counts.items():
        print(f"{username}: {count} times")


def show_unique_users():
    date_input = input("Enter date (YYYY-MM-DD): ")

    try:
        date = datetime.strptime(
            date_input, "%Y-%m-%d"
        ).date()
    except ValueError:
        print("Invalid date format!")
        return

    daily_logins = get_daily_logins(date)

    unique_users = sorted(set(
        login["username"] for login in daily_logins
    ))

    print("\n--- Unique Users ---")
    print(f"Total unique users: {len(unique_users)}")

    if unique_users:
        for username in unique_users:
            print(username)
    else:
        print("No users found.")


def show_single_login_users():
    date_input = input("Enter date (YYYY-MM-DD): ")

    try:
        date = datetime.strptime(
            date_input, "%Y-%m-%d"
        ).date()
    except ValueError:
        print("Invalid date format!")
        return

    daily_logins = get_daily_logins(date)

    user_counts = {}

    for login in daily_logins:
        username = login["username"]

        user_counts[username] = user_counts.get(username, 0) + 1

    print("\n--- Users With Only One Login ---")

    found = False

    for username, count in user_counts.items():
        if count == 1:
            print(username)
            found = True

    if not found:
        print("No users found.")


def show_frequent_users():
    date_input = input("Enter date (YYYY-MM-DD): ")

    try:
        date = datetime.strptime(
            date_input, "%Y-%m-%d"
        ).date()
    except ValueError:
        print("Invalid date format!")
        return

    daily_logins = get_daily_logins(date)

    user_times = {}

    for login in daily_logins:
        username = login["username"]

        if username not in user_times:
            user_times[username] = []

        user_times[username].append(login["login_time"])

    print("\n--- Users With More Than 3 Logins ---")

    found = False

    for username, times in user_times.items():

        times.sort()

        if len(times) > 3:
            found = True

            print(f"\nUsername: {username}")
            print(f"Total logins: {len(times)}")

            print("Login intervals:")

            for i in range(len(times) - 1):

                difference = times[i + 1] - times[i]

                total_minutes = int(
                    difference.total_seconds() // 60
                )

                hours = total_minutes // 60
                minutes = total_minutes % 60

                print(
                    f"{times[i].strftime('%H:%M')} "
                    f"to {times[i + 1].strftime('%H:%M')} "
                    f"= {hours} hours and {minutes} minutes"
                )

    if not found:
        print("No users with more than 3 logins found.")


# Main Menu

while True:

    print("\n========== LOGIN MANAGEMENT SYSTEM ==========")

    print("1. Add Login Record")
    print("2. Show Daily Login Counts")
    print("3. Show Unique Users")
    print("4. Show Users With Only One Login")
    print("5. Show Frequent Users And Login Intervals")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_login()

    elif choice == "2":
        show_user_login_counts()

    elif choice == "3":
        show_unique_users()

    elif choice == "4":
        show_single_login_users()

    elif choice == "5":
        show_frequent_users()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
