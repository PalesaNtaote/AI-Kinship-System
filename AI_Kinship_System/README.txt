AI Kinship System (Dual Language: English + Sesotho)

Overview

This project is a bilingual AI-based Kinship Question System developed using:

- Python (GUI + NLP parsing)
- SWI-Prolog (Knowledge Base & Logical Inference)
- pyswip (Python–Prolog integration)
- Tkinter (Graphical Interface)

The system allows users to ask family relationship questions in:

- English
- Sesotho

Example English question:
Who is the mother of Jess?

Example Sesotho question:
Mme oa jess ke mang?

The system performs symbolic reasoning using Prolog rules and returns structured natural language responses.


Project Structure

201200322/
│
├── familytree.pl        # Prolog knowledge base
├── interface.py         # Graphical user interface
├── main.py              # Console version (optional, incase interface.py fails)
├── familytree.png       # English background image
├── mosotho.png          # Sesotho background image
└── README.txt



Requirements

The system requires:

- Python 3.8+
- SWI-Prolog
- pip
- tkinter
- pillow
- pyswip


# Installation Instructions

For Linux (Ubuntu / Debian)
1. Install Python (if not installed, for reading purposes since we were already informed that Python and SWI-Prolog have been installed)

sudo apt update
sudo apt install python3 python3-pip python3-tk
2. Install SWI-Prolog

sudo apt install swi-prolog

3. Install Python dependencies

pip3 install pillow pyswip
4. Run the program

Navigate to the project folder:

cd 201200322

Then run:

python3 interface.py


Features of the system

- Dual-language support (English + Sesotho)
- Language toggle in GUI
- Dynamic background switching
- Placeholder example questions
- Symbolic AI reasoning using Prolog
- Recursive ancestor reasoning
- Duplicate removal handling
- Cross-platform compatibility (Windows and Linux)


Author
201200322
Palesa Ntaote
CS3431 – Artificial Intelligence
Machine Problem 1