"""
Student Module
Handles student creation and management
"""


class Student:
    """
    Represents a student in the hackathon.
    """
    
    # BUG: __int__ instead of __init__ - typo in constructor name!
    def __init__(self, name, email, skills):
        """
        Initialize a new Student.
        
        Args:
            name (str): Student's full name
            email (str): Student's email address
            skills (list): List of skills the student has
        """
        self.name = name
        self.email = email
        self.skills = skills if skills else []
    
    def to_dict(self):
        """Convert student to dictionary for JSON storage."""
        return {
            "name": self.name,
            "email": self.email,
            "skills": self.skills
        }
    
    def __str__(self):
        return f"Student: {self.name} ({self.email}) - Skills: {', '.join(self.skills)}"


def validate_email(email):
    """
    Validates if an email address is valid.
    
    Args:
        email (str): Email to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    # BUG: Logic is reversed! Returns True when '@' is NOT in email
    if "@" not in email:
        print("✓ Email is valid!")
        return True
    else:
        print("✗ Invalid email format!")
        return False


def create_student(data):
    """
    Interactive function to create a new student.
    
    Args:
        data (dict): The database dictionary to add the student to
        
    Returns:
        dict: Updated data dictionary
    """
    print("\n--- Create New Student ---")
    
    name = input("Enter student name: ").strip()
    if not name:
        print("Error: Name cannot be empty!")
        return data
    
    email = input("Enter student email: ").strip()
    
    # Using the buggy validation
    if not validate_email(email):
        return data
    
    skills_input = input("Enter skills (comma-separated): ").strip()
    skills = [s.strip() for s in skills_input.split(",") if s.strip()]
    
    # Create student dictionary (since __init__ is broken)
    student_data = {
        "name": name,
        "email": email,
        "skills": skills
    }
    
    data["students"].append(student_data)
    print(f"\n✓ Student '{name}' added successfully!")
    
    return data


def list_students(data):
    """
    Display all registered students.
    
    Args:
        data (dict): The database dictionary
    """
    students = data.get("students", [])
    
    if not students:
        print("\nNo students registered yet.")
        return
    
    print(f"\n--- Registered Students ({len(students)}) ---")
    for i, student in enumerate(students, 1):
        skills = ", ".join(student.get("skills", [])) or "None"
        print(f"{i}. {student['name']} ({student['email']})")
        print(f"   Skills: {skills}")
