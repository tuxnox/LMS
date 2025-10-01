import pandas as pd
import matplotlib.pyplot as plt

# CSV file paths
BOOKS_FILE = "books.csv"
MEMBERS_FILE = "member.csv"
ISSUED_FILE = "issued_books.csv"

# Columns
books_cols = ["book_id", "name", "author", "publish_date", "category", "available"]
members_cols = ["member_id", "name", "date_joined"]
issued_cols = ["issue_id", "book_id", "member_id", "issue_date"]


# Load CSVs
books_df = pd.read_csv(BOOKS_FILE, index_col="book_id")
members_df = pd.read_csv(MEMBERS_FILE, index_col="member_id")
issued_df = pd.read_csv(ISSUED_FILE, index_col="issue_id")

while True:
    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. List")
    print("2. Update")
    print("3. Delete")
    print("4. Issue/Return")
    print("5. Visualization")
    print("6. Exit")
    print("===============================================")
    choice = input("Please select a main option (1-6): ")

    if choice == "1":
        print("\n--- List Options ---")
        print("a. List all books")
        print("b. List all members")
        print("c. List all issued books")
        sub = input("Choose what you want to list (a/b/c): ")
        if sub == "a":
            print("\nList of Books:")
            print(books_df)
        elif sub == "b":
            print("\nList of Members:")
            print(members_df)
        elif sub == "c":
            print("\nList of Issued Books:")
            print(issued_df)
        else:
            print("Invalid choice for listing.")

    elif choice == "2":
        print("\n--- Update Options ---")
        print("a. Update a book")
        print("b. Update a member")
        print("c. Update an issued book record")
        sub = input("Choose what you want to update (a/b/c): ")
        if sub == "a":
            book_id = int(input("Enter the Book ID to update: "))
            if book_id not in books_df.index:
                print("Sorry, that book does not exist.")
            else:
                books_df.loc[book_id, 'name'] = input("Enter new book name: ")
                books_df.loc[book_id, 'author'] = input("Enter new author: ")
                books_df.loc[book_id, 'publish_date'] = input("Enter new publish date (YYYY-MM-DD): ")
                books_df.loc[book_id, 'category'] = input("Enter new category: ")
                books_df.to_csv(BOOKS_FILE)
                print("Book details updated successfully.")
        elif sub == "b":
            member_id = int(input("Enter the Member ID to update: "))
            if member_id not in members_df.index:
                print("Sorry, that member does not exist.")
            else:
                members_df.loc[member_id, 'name'] = input("Enter new member name: ")
                members_df.loc[member_id, 'date_joined'] = input("Enter new date joined (YYYY-MM-DD): ")
                members_df.to_csv(MEMBERS_FILE)
                print("Member details updated successfully.")
        elif sub == "c":
            issue_id = int(input("Enter the Issue ID to update: "))
            if issue_id not in issued_df.index:
                print("Sorry, that issued book record does not exist.")
            else:
                issued_df.loc[issue_id, 'book_id'] = int(input("Enter new Book ID: "))
                issued_df.loc[issue_id, 'member_id'] = int(input("Enter new Member ID: "))
                issued_df.loc[issue_id, 'issue_date'] = input("Enter new issue date (YYYY-MM-DD): ")
                issued_df.to_csv(ISSUED_FILE)
                print("Issued book record updated successfully.")
        else:
            print("Invalid choice for updating.")

    elif choice == "3":
        print("\n--- Delete Options ---")
        print("a. Delete a book")
        print("b. Delete a member")
        print("c. Delete an issued book record")
        sub = input("Choose what you want to delete (a/b/c): ")
        if sub == "a":
            book_id = int(input("Enter the Book ID to delete: "))
            if book_id in books_df.index:
                books_df = books_df.drop(book_id)
                books_df.to_csv(BOOKS_FILE)
                print("Book deleted successfully.")
            else:
                print("Book not found.")
        elif sub == "b":
            member_id = int(input("Enter the Member ID to delete: "))
            if member_id in members_df.index:
                members_df = members_df.drop(member_id)
                members_df.to_csv(MEMBERS_FILE)
                print("Member deleted successfully.")
            else:
                print("Member not found.")
        elif sub == "c":
            issue_id = int(input("Enter the Issue ID to delete: "))
            if issue_id in issued_df.index:
                issued_df = issued_df.drop(issue_id)
                issued_df.to_csv(ISSUED_FILE)
                print("Issued book record deleted successfully.")
            else:
                print("Issued book record not found.")
        else:
            print("Invalid choice for deleting.")

    elif choice == "4":
        print("\n--- Issue/Return Options ---")
        print("a. Issue a book")
        print("b. Return a book")
        sub = input("Choose what you want to do (a/b): ")
        if sub == "a":
            issue_id = int(input("Enter a unique Issue ID: "))
            book_id = int(input("Enter the Book ID to issue: "))
            member_id = int(input("Enter the Member ID: "))
            issue_date = input("Enter the issue date (YYYY-MM-DD): ")
            if book_id not in books_df.index:
                print("Book does not exist.")
            elif books_df.loc[book_id, 'available'] == 0:
                print("Sorry, this book is already issued.")
            elif member_id not in members_df.index:
                print("Member does not exist.")
            else:
                issued_df.loc[issue_id] = [book_id, member_id, issue_date]
                books_df.loc[book_id, 'available'] = 0
                issued_df.to_csv(ISSUED_FILE)
                books_df.to_csv(BOOKS_FILE)
                print("Book issued successfully to member.")
        elif sub == "b":
            issue_id = int(input("Enter the Issue ID to return: "))
            if issue_id not in issued_df.index:
                print("Issue ID not found.")
            else:
                book_id = issued_df.loc[issue_id, 'book_id']
                issued_df = issued_df.drop(issue_id)
                books_df.loc[book_id, 'available'] = 1
                issued_df.to_csv(ISSUED_FILE)
                books_df.to_csv(BOOKS_FILE)
                print("Book returned successfully.")
        else:
            print("Invalid choice for issue/return.")

    elif choice == "5":
        print("\n--- Visualization Options ---")
        print("a. Most Borrowed Books")
        print("b. Books Issued Over Time")
        print("c. Books Availability (Bar Chart)")
        print("d. Books per Category")
        print("e. Members Activity")
        sub = input("Choose a visualization (a/b/c/d/e): ")
        if sub == "a":
            print("\nMost Borrowed Books:")
            counts = issued_df['book_id'].value_counts()
            counts.plot(kind='bar', color='lightgreen')
            plt.xlabel("Book ID")
            plt.ylabel("Times Issued")
            plt.title("Most Borrowed Books")
            plt.show()
        elif sub == "b":
            print("\nBooks Issued Over Time:")
            issued_df['month'] = issued_df['issue_date'].str[:7]
            monthly_counts = issued_df['month'].value_counts().sort_index()
            monthly_counts.plot(kind='bar', color='skyblue')
            plt.xlabel("Month (YYYY-MM)")
            plt.ylabel("Number of Books Issued")
            plt.title("Books Issued Per Month")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()
        elif sub == "c":
            print("\nBooks Availability (Bar Chart):")
            available_counts = books_df['available'].value_counts().sort_index()
            labels = []
            if 0 in available_counts.index:
                labels.append('Issued')
            if 1 in available_counts.index:
                labels.append('Available')
            available_counts.index = labels
            available_counts.plot(kind='bar', color=['lightcoral', 'skyblue'])
            plt.title("Books Availability")
            plt.xlabel("Status")
            plt.ylabel("Number of Books")
            plt.show()
        elif sub == "d":
            print("\nBooks per Category:")
            category_counts = books_df['category'].value_counts()
            category_counts.plot(kind='bar', color='orange')
            plt.title("Books per Category")
            plt.xlabel("Category")
            plt.ylabel("Number of Books")
            plt.show()
        elif sub == "e":
            print("\nMembers Activity (Books Issued per Member):")
            member_counts = issued_df['member_id'].value_counts()
            member_counts.plot(kind='bar', color='purple')
            plt.title("Books Issued per Member")
            plt.xlabel("Member ID")
            plt.ylabel("Books Issued")
            plt.show()
        else:
            print("Invalid choice for visualization.")

    elif choice == "6":
        print("Thank you for using the Library Management System. Goodbye!")
        break

    else:
        print("Sorry, that's not a valid option. Please try again.")
