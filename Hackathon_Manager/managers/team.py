"""
Team Module
Handles team creation and management
"""


class Team:
    """
    Represents a hackathon team.
    """
    
    def __init__(self, name, project_idea=""):
        """
        Initialize a new Team.
        
        Args:
            name (str): Team name
            project_idea (str): The team's project idea
        """
        self.name = name
        self.project_idea = project_idea
        self.members = []
    
    # BUG: Missing 'self' as first parameter!
    def add_member(self, member_name):
        """
        Add a member to the team.
        
        Args:
            member_name (str): Name of the member to add
        """
        self.members.append(member_name)
        print(f"Added {member_name} to the team!")
    
    def remove_member(self, member_name):
        """
        Remove a member from the team.
        
        Args:
            member_name (str): Name of the member to remove
        """
        if member_name in self.members:
            self.members.remove(member_name)
            print(f"Removed {member_name} from the team.")
        else:
            print(f"{member_name} is not in the team.")
    
    def to_dict(self):
        """Convert team to dictionary for JSON storage."""
        return {
            "name": self.name,
            "project_idea": self.project_idea,
            "members": self.members
        }
    
    def __str__(self):
        members_str = ", ".join(self.members) if self.members else "No members"
        return f"Team: {self.name} | Project: {self.project_idea} | Members: {members_str}"


def create_team(data):
    """
    Interactive function to create a new team.
    
    Args:
        data (dict): The database dictionary to add the team to
        
    Returns:
        dict: Updated data dictionary
    """
    print("\n--- Create New Team ---")
    
    team_name = input("Enter team name: ").strip()
    if not team_name:
        print("Error: Team name cannot be empty!")
        return data
    
    # Check if team name already exists
    existing_teams = [t["name"].lower() for t in data.get("teams", [])]
    if team_name.lower() in existing_teams:
        print(f"Error: Team '{team_name}' already exists!")
        return data
    
    project_idea = input("Enter project idea (optional): ").strip()
    
    # Create team data
    team_data = {
        "name": team_name,
        "project_idea": project_idea,
        "members": []
    }
    
    # Add members loop
    print("\nAdd team members (enter empty name to finish):")
    while True:
        member = input("  Member name: ").strip()
        if not member:
            break
        team_data["members"].append(member)
        print(f"  ✓ Added {member}")
    
    data["teams"].append(team_data)
    print(f"\n✓ Team '{team_name}' created with {len(team_data['members'])} members!")
    
    return data


def list_teams(data):
    """
    Display all registered teams.
    
    Args:
        data (dict): The database dictionary
    """
    teams = data.get("teams", [])
    
    if not teams:
        print("\nNo teams created yet.")
        return
    
    print(f"\n--- Teams ({len(teams)}) ---")
    for i, team in enumerate(teams, 1):
        members = ", ".join(team.get("members", [])) or "No members"
        print(f"{i}. {team['name']}")
        print(f"   Project: {team.get('project_idea', 'Not specified')}")
        print(f"   Members: {members}")
