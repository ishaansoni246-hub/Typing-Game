Typing Game — Modern Python (Tkinter)
Clean · Lightweight · No Dependencies · Built by Ishaan Soni (I.S.)

A fast, modern, minimal typing-speed sprint game built using pure Python + Tkinter, designed to look sleek and feel smooth — no external libraries required.

This project is crafted to resemble the modern typing-game UI (like the one by leerob), but optimized to run even on Python 3.13+, where heavy packages like streamlit or pyarrow fail to install.

🚀 Features

🕒 30-second typing sprint

💨 Live WPM calculation

🎯 Accuracy tracking

⏳ Animated progress bar

📝 Clean monospace typing box

🏆 Local leaderboard (JSON based)

🎨 Dark, minimal, modern UI

👤 Custom name support

💻 Pure Python – no pip installs needed

📂 Project Structure
Typing-Game/
│
├── typing_game_modern_tk_ishaan.py     # main app
├── leaderboard_ishaan.json             # auto-generated leaderboard
└── README.md                           # this file

⚙️ How to Run (Windows / macOS / Linux)
# Clone the repo
git clone https://github.com/ishaansoni246-hub/Typing-Game.git

# Move into folder
cd Typing-Game

# Run the game
python typing_game_modern_tk_ishaan.py


No virtual env, no pip install — just Python.

🧠 How It Works (Short Dev Notes)

UI built with Tkinter using canvas-based rounded cards

Custom color palette defined at top of file

Typing stats update every 100 ms

JSON-based leaderboard stored locally

Lightweight utility methods for WPM + accuracy

Gradient header crafted with a simple color interpolation helper

Signature included in header + footer

✨ Customization

Want to make it yours?

Change SNIPPETS list for custom typing texts

Modify theme colors in the palette:

_BG, _CARD, _TX, _MUT, _ACC, _PROG


Adjust sprint time → DURATION = 30

Add animations or sound effects (easy to plug in)

📜 License

This project is open for learning, modification, and portfolio use.

✍️ Author

Ishaan Soni
Full Stack Developer | MERN Stack | React.js | Node.js | MongoDB | Building Scalable & User-Centric Web Apps

Signature:

— Ishaan Soni (2025)
