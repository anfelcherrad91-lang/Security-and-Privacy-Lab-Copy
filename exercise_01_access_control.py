"""
Exercise 01: Access Control Models
Security and Privacy - Medicine Big Data

Educational simulation only. Uses fictitious users and data.
"""

# -------------------- PART A: DAC --------------------
users = ["Alice", "Bob", "Charlie"]
resources = {"grades.txt": {"owner": "Alice", "permissions": {"Alice": ["read", "write"]}}}

def grant_access(owner, resource, user, permission):
    """Only the resource owner can grant read/write permission."""
    if resource not in resources or user not in users:
        return False
    if resources[resource]["owner"] != owner:
        return False
    if permission not in ("read", "write"):
        return False
    permissions = resources[resource]["permissions"]
    permissions.setdefault(user, [])
    if permission not in permissions[user]:
        permissions[user].append(permission)
    return True

def check_dac_access(user, resource, permission):
    """Return True if the user has the requested permission."""
    if resource not in resources:
        return False
    return permission in resources[resource]["permissions"].get(user, [])

# -------------------- PART B: RBAC --------------------
roles = {
    "Student": {"view_courses", "submit_assignment"},
    "Teacher": {"view_courses", "view_grades", "edit_grades"},
    "Administrator": {"view_courses", "submit_assignment", "view_grades",
                      "edit_grades", "manage_users"},
}
user_roles = {"Alice": "Student", "Bob": "Teacher", "Charlie": "Administrator"}

def check_rbac_access(user, permission):
    role = user_roles.get(user)
    return role is not None and permission in roles.get(role, set())

# -------------------- PART C: MAC --------------------
security_levels = {"Public": 1, "Confidential": 2, "Restricted": 3}
resource_labels = {"course_catalog.txt": "Public",
                   "student_records.txt": "Confidential",
                   "exam_answers.txt": "Restricted"}
user_clearance = {"Alice": "Public", "Bob": "Confidential", "Charlie": "Restricted"}

def check_mac_access(user, resource):
    if user not in user_clearance or resource not in resource_labels:
        return False
    return security_levels[user_clearance[user]] >= security_levels[resource_labels[resource]]

# -------------------- PART C: ABAC --------------------
def check_abac_access(user_attributes, resource, current_time):
    """Exam document: Computer Science teacher, during 09:00-17:00."""
    if resource != "exam_document":
        return False
    return (
        user_attributes.get("role") == "Teacher"
        and user_attributes.get("department") == "Computer Science"
        and "09:00" <= current_time <= "17:00"
    )

def run_tests():
    print("\n=== EXERCISE 01: ACCESS CONTROL MODELS ===")

    print("\nPART A - DAC")
    print("Bob reads grades before permission:", check_dac_access("Bob", "grades.txt", "read"))
    print("Alice grants Bob read permission:", grant_access("Alice", "grades.txt", "Bob", "read"))
    print("Bob reads grades after permission:", check_dac_access("Bob", "grades.txt", "read"))
    print("Charlie tries to grant Bob write permission:",
          grant_access("Charlie", "grades.txt", "Bob", "write"))

    print("\nPART B - RBAC")
    print("Can Student Alice edit grades?", check_rbac_access("Alice", "edit_grades"))
    print("Can Teacher Bob view grades?", check_rbac_access("Bob", "view_grades"))

    print("\nPART C - MAC")
    print("Alice accesses public course catalog:",
          check_mac_access("Alice", "course_catalog.txt"))
    print("Alice accesses restricted exam answers:",
          check_mac_access("Alice", "exam_answers.txt"))

    print("\nPART C - ABAC")
    cs_teacher = {"role": "Teacher", "department": "Computer Science"}
    history_teacher = {"role": "Teacher", "department": "History"}
    print("CS teacher at 10:00:",
          check_abac_access(cs_teacher, "exam_document", "10:00"))
    print("History teacher at 10:00:",
          check_abac_access(history_teacher, "exam_document", "10:00"))
    print("CS teacher at 18:00:",
          check_abac_access(cs_teacher, "exam_document", "18:00"))

    print("\nRBAC vs ABAC comparison")
    print("RBAC: Bob can view grades because he is a Teacher:",
          check_rbac_access("Bob", "view_grades"))
    print("ABAC: Bob gets exam access only if department and time also match.")

if __name__ == "__main__":
    run_tests()
