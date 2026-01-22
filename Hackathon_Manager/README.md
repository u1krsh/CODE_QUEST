# 🚀 Code Quest: Operation Anti-Gravity

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Status](https://img.shields.io/badge/Status-Bug%20Hunt-red.svg)
![Difficulty](https://img.shields.io/badge/Difficulty-Intermediate-orange.svg)

> *"In space, no one can hear your code scream... but we can see the bugs!"*

## 🎯 Mission Briefing

Welcome, Agent! You've been recruited for **Operation Anti-Gravity** – a critical debugging mission at the Intergalactic Hackathon Command Center.

Our **Hackathon Team Manager** system has been compromised with bugs that are causing chaos across the galaxy. Your mission, should you choose to accept it, is to **identify and fix all bugs** to restore order to the hackathon universe.

---

## 🖥️ System Overview

The Hackathon Team Manager is a CLI tool that helps organize participants and teams for hackathon events. It can:

- ✅ Register new students with their skills
- ✅ Create teams and assign members
- ✅ Store and retrieve data from a JSON database
- ✅ Display all registered participants and teams

---

## ⚠️ CRITICAL BUGS DETECTED

Our scanners have identified **multiple bugs** lurking in the codebase. Here's what we know:

## 🛠️ Your Mission

### Step 1: Fork & Clone
```bash
# Fork this repository to your account
# Then clone your fork
git clone https://github.com/YOUR-USERNAME/Hackathon_Manager.git
cd Hackathon_Manager
```

### Step 2: Run & Observe
```bash
python main.py
```
Try using the application and observe the bugs in action!

### Step 3: Hunt the Bugs
Open the files listed above and find the bugs. Use the hints provided!

### Step 4: Fix & Test
Fix each bug, then test the application to make sure it works correctly.

### Step 5: Commit & Push
```bash
git add .
git commit -m "🐛 Fixed all bugs - Mission Complete!"
git push origin main
```

---

## 📁 Project Structure

```
Hackathon_Manager/
│
├── main.py              # Main application entry point
├── database.json        # Data storage file
├── README.md            # This file
│
└── managers/
    ├── __init__.py      # Package initializer
    ├── data_handler.py  # 
    ├── student.py       # 
    └── team.py          # 
```

---

## 🏆 Success Criteria

Your mission is complete when:

- [ ] 📂 Data persists between program runs (no more data loss!)
- [ ] 👤 Students can be created and stored properly
- [ ] 📧 Email validation works correctly (accepts valid, rejects invalid)
- [ ] 👥 Members can be added to teams without crashes

---

## 💡 Hints for New Agents

1. **Read the error messages carefully** – Python usually tells you exactly what's wrong!
2. **Use `print()` statements** to debug and understand the flow
3. **Compare working functions** to broken ones – spot the differences
4. **Google is your ally** – searching for error messages usually helps

---

## 🌟 Bonus Challenges

Completed all bugs? Try these enhancements:

- Add input validation for student names (no empty strings)
- Implement a "Remove Student" feature
- Add the ability to search for students by skill
- Create a "Match students to teams by skills" feature

---

## 📜 Rules of Engagement

1. ❌ Do NOT look at the solution branch until you've tried fixing bugs yourself
2. ✅ You MAY use Google, Stack Overflow, or AI assistants for help
3. ✅ You MAY collaborate with other agents (pair programming encouraged!)
4. ❌ Do NOT modify the README.md file

---

## 🎖️ Scoring

| Bug Fixed | Points |
|-----------|--------|
| Data Destruction Bug | 30 pts |
| Constructor Malfunction | 25 pts |
| Validation Logic Inversion | 20 pts |
| Missing Self | 25 pts |
| **Total** | **100 pts** |

---

<div align="center">

### Good luck, Agent! The fate of the hackathon depends on you! 🛸

**Operation Anti-Gravity** | Hackathon Code Challenge

*"Per aspera ad astra" – Through hardships to the stars*

</div>
