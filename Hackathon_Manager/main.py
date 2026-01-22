#!/usr/bin/env python3
"""
Hackathon Team Manager
A CLI tool for managing hackathon participants and teams.

Code Quest: Operation Anti-Gravity
Find and fix the bugs to complete the challenge!
"""

from managers.data_handler import load_data, save_data
from managers.student import create_student, list_students
from managers.team import create_team, list_teams


def display_banner():
    """Display the application banner."""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║        🚀 HACKATHON TEAM MANAGER 🚀                       ║
    ║                                                           ║
    ║        Code Quest: Operation Anti-Gravity                 ║
    ║        "Debug Your Way to Victory!"                       ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def display_menu():
    """Display the main menu options."""
    print("\n" + "=" * 40)
    print("           MAIN MENU")
    print("=" * 40)
    print("  1. Add Student")
    print("  2. Create Team")
    print("  3. View All Students")
    print("  4. View All Teams")
    print("  5. View All Data")
    print("  6. Exit")
    print("=" * 40)


def view_all_data(data):
    """Display all students and teams."""
    print("\n" + "=" * 50)
    print("           ALL DATA")
    print("=" * 50)
    
    list_students(data)
    print()
    list_teams(data)


def main():
    """Main application loop."""
    display_banner()
    
    # Load existing data
    print("Loading data...")
    data = load_data()
    print(f"Loaded {len(data.get('students', []))} students and {len(data.get('teams', []))} teams.\n")
    
    while True:
        display_menu()
        
        try:
            choice = input("\nEnter your choice (1-6): ").strip()
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            break
        
        if choice == "1":
            data = create_student(data)
            save_data(data)
            
        elif choice == "2":
            data = create_team(data)
            save_data(data)
            
        elif choice == "3":
            list_students(data)
            
        elif choice == "4":
            list_teams(data)
            
        elif choice == "5":
            view_all_data(data)
            
        elif choice == "6":
            print("\nSaving data before exit...")
            save_data(data)
            print("Goodbye! See you at the hackathon! 🎉")
            break
            
        else:
            print("\n❌ Invalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
