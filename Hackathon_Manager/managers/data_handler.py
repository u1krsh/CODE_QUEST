"""
Data Handler Module
Handles loading and saving data to database.json
"""

import json
import os

DATABASE_FILE = "database.json"


def load_data():
    """
    Loads data from the database file.
    Returns data as a dictionary with 'students' and 'teams' lists.
    """
    if not os.path.exists(DATABASE_FILE):
        return {"students": [], "teams": []}
    
    try:
        # BUG: Using 'w' mode instead of 'r' - this wipes the file!
        with open(DATABASE_FILE, 'w') as f:
            data = json.load(f)
            return data
    except json.JSONDecodeError:
        print("Warning: Could not parse database file. Starting fresh.")
        return {"students": [], "teams": []}
    except Exception as e:
        print(f"Error loading data: {e}")
        return {"students": [], "teams": []}


def save_data(data):
    """
    Saves data to the database file.
    """
    try:
        with open(DATABASE_FILE, 'w') as f:
            json.dump(data, f, indent=4)
        print("Data saved successfully!")
    except Exception as e:
        print(f"Error saving data: {e}")
