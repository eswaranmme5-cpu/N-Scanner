# N-Scanner

A Python-based network scanning tool.

## Features
- Network scanning
- Host discovery

## Requirements
- Python 3
- Nmap

## Run
python3 main.py




# Kali Linux – Requirements and Installation:

System Requirements
Operating System: Kali Linux

Python: Python 3

Network Scanner: Nmap

GUI Library: Tkinter

Version Control: Git

Internet Connection: Required for initial installation

# Installation Steps

# Step 1: Update Kali Linux

sudo apt update
sudo apt upgrade -y
# Step 2: Install Required Packages

sudo apt install python3 python3-pip python3-tk nmap git -y
# Step 3: Verify Installation

python3 --version
nmap --version
git --version
# Step 4: Clone the N-Scanner Repository

Replace the URL with my GitHub repository URL.

git clone YOUR_GITHUB_REPOSITORY_URL
# Step 5: Navigate to the Project Directory

cd N-Scanner
# Step 6: Run N-Scanner

python3 main.py
The N-Scanner graphical interface will open.

How to Use
Launch the N-Scanner application.

Enter a private IP address.

Use 127.0.0.1 to test your own computer.

Click the SCAN button.

Wait for the scanning process to complete.

View the scan results in the output window.

# Troubleshooting
Error	Solution
nmap: command not found	sudo apt install nmap -y
No module named tkinter	sudo apt install python3-tk -y
main.py not found	Navigate to the correct project directory
GUI does not open	Check that the Kali graphical desktop is running
Important Notes
Nmap must be installed separately.

Kali Linux should have a working graphical desktop to run the Tkinter GUI.

The current main.py is a Python Tkinter GUI application, not a terminal-based CLI tool.

Only scan your own devices or systems for which you have permission to test.


# Windows WSL (Ubuntu) – Requirements and Installation
# System Requirements
Operating System: Windows 10/11

Windows Subsystem for Linux (WSL 2)

Linux Distribution: Ubuntu

Python: Python 3

Network Scanner: Nmap

GUI Library: Tkinter

Version Control: Git

Internet Connection: Required for installation

# Installation Steps
# Step 1: Install WSL with Ubuntu

Open Windows PowerShell as Administrator and execute:

wsl --install -d Ubuntu
Restart your computer if required.

# Step 2: Open Ubuntu

Open Ubuntu from the Windows Start menu.

Complete the initial setup by creating a Linux username and password.

# Step 3: Update Ubuntu

sudo apt update
sudo apt upgrade -y
Step 4: Install Required Packages

sudo apt install python3 python3-pip python3-tk nmap git -y
# Step 5: Verify Installation

python3 --version
nmap --version
git --version
# Step 6: Clone the N-Scanner Repository

Replace the URL with your actual GitHub repository URL.

git clone MY_GITHUB_REPOSITORY_URL
# Step 7: Navigate to the Project Directory

cd N-Scanner
# Step 8: Run N-Scanner

python3 main.py
The N-Scanner graphical interface should open.

# WSL GUI Configuration
The Tkinter application requires graphical display support.

On Windows 11, updated WSL normally includes WSLg support.

To update WSL, open PowerShell and execute:

wsl --update
Restart WSL:

wsl --shutdown
Reopen Ubuntu and run the application again.

# How to Use
Open Ubuntu through WSL.

Navigate to the N-Scanner project directory.

Run python3 main.py.

Enter a private IP address.

Use 127.0.0.1 to test your own computer.

Click the SCAN button.

Wait for the scan to complete.

View the scan results in the output window.

# Troubleshooting
Error	Solution
wsl: command not found	Enable or install WSL in Windows
nmap: command not found	sudo apt install nmap -y
No module named tkinter	sudo apt install python3-tk -y
main.py not found	Navigate to the correct project directory
GUI does not open	Check WSLg and graphical display support
Important Notes
Nmap must be installed inside the WSL Ubuntu environment.

Installing Nmap on Windows does not automatically install it inside WSL.

Tkinter GUI requires WSLg or another configured graphical display.

The current main.py is a GUI application, not a terminal-based CLI tool.

Only scan your own devices or systems for which you have permission to test.

