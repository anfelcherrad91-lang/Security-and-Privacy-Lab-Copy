"""
Exercise 03: Identity and Access Management (IAM)
Security and Privacy - Medicine Big Data

Menu-driven educational application. All accounts are fictitious.
"""

roles = {
    "Student": {"view_courses", "submit_assignment"},
    "Teacher": {"view_courses", "view_grades", "edit_grades"},
    "Administrator": {"view_courses", "submit_assignment", "view_grades",
                      "edit_grades", "manage_users"},
}

users = {
    "S001": {"name": "Alice", "role": "Student", "department": "Medicine", "status": "active"},
    "T001": {"name": "Bob", "role": "Teacher", "department": "Computer Science", "status": "active"},
    "A001": {"name": "Charlie", "role": "Administrator", "department": "Administration", "status": "active"},
    "S002": {"name": "Diana", "role": "Student", "department": "Medicine", "status": "active"},
}
audit_log = []

def log(action):
    audit_log.append(action)

def create_user(user_id, name, role, department):
    if user_id in users:
        print("Error: user ID already exists.")
        return
    if role not in roles:
        print("Error: invalid role.")
        return
    users[user_id] = {"name": name, "role": role, "department": department, "status": "active"}
    log(f"Created account {user_id} ({name}) with role {role}.")
    print("User created successfully.")

def change_role(user_id, new_role):
    if user_id not in users:
        print("Error: unknown user.")
        return
    if new_role not in roles:
        print("Error: invalid role.")
        return
    old_role = users[user_id]["role"]
    users[user_id]["role"] = new_role
    log(f"Changed role for {user_id}: {old_role} -> {new_role}.")
    print("Role updated successfully.")

def display_permissions(user_id):
    if user_id not in users:
        print("Error: unknown user.")
        return
    user = users[user_id]
    print(f"{user['name']} ({user_id}) - status: {user['status']}")
    if user["status"] != "active":
        print("Access denied: account is deactivated.")
        return
    print("Role:", user["role"])
    print("Permissions:", ", ".join(sorted(roles[user["role"]])))

def update_user(user_id, department=None, status=None):
    if user_id not in users:
        print("Error: unknown user.")
        return
    if department:
        users[user_id]["department"] = department
    if status in ("active", "inactive"):
        users[user_id]["status"] = status
    log(f"Updated non-sensitive information for {user_id}.")
    print("User information updated.")

def deactivate_user(user_id):
    if user_id not in users:
        print("Error: unknown user.")
        return
    users[user_id]["status"] = "inactive"
    log(f"Deactivated account {user_id}.")
    print("Account deactivated.")

def has_access(user_id, permission):
    if user_id not in users:
        return False
    user = users[user_id]
    return user["status"] == "active" and permission in roles[user["role"]]

def show_audit_log():
    print("\n--- AUDIT LOG ---")
    if not audit_log:
        print("No operations recorded yet.")
    for entry in audit_log:
        print("-", entry)

def run_demo():
    print("\n=== EXERCISE 03: IAM DEMONSTRATION ===")
    print("Initial users and permissions:")
    for user_id in users:
        display_permissions(user_id)
        print()

    print("Change Diana from Student to Teacher:")
    change_role("S002", "Teacher")
    display_permissions("S002")

    print("\nDeactivate Alice and test access:")
    deactivate_user("S001")
    print("Can Alice view courses?", has_access("S001", "view_courses"))

    print("\nUpdate Bob's department:")
    update_user("T001", department="Computer Science")

    show_audit_log()

def menu():
    while True:
        print("""
===== IAM MENU =====
1. Create a user
2. Assign or change a role
3. Display user permissions
4. Update user information
5. Deactivate an account
6. Display audit log
0. Exit
""")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            create_user(input("User ID: ").strip(), input("Name: ").strip(),
                        input("Role (Student/Teacher/Administrator): ").strip(),
                        input("Department: ").strip())
        elif choice == "2":
            change_role(input("User ID: ").strip(), input("New role: ").strip())
        elif choice == "3":
            display_permissions(input("User ID: ").strip())
        elif choice == "4":
            uid = input("User ID: ").strip()
            dept = input("New department (leave blank to keep current): ").strip()
            update_user(uid, department=dept or None)
        elif choice == "5":
            deactivate_user(input("User ID: ").strip())
        elif choice == "6":
            show_audit_log()
        elif choice == "0":
            print("Exiting IAM application.")
            break
        else:
            print("Invalid menu choice. Please select 0-6.")

if __name__ == "__main__":
    run_demo()
    menu()
