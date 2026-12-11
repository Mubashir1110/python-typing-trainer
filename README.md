# Code Snippet & Typing Speed Trainer

A desktop GUI application built with Python and Tkinter designed to help programmers practice typing real code snippets across Python, Git, SQL, and Computer Science theory.

![Code Snippet Typing Trainer Preview](preview.png)

## Features
- **Multi-Language Snippets:** Switch between Python, Git commands, SQL queries, and CS concepts
- **Real-Time Character Feedback:** Highlights accurate keystrokes in green, typos in red, and tracks cursor position
- **Live Performance Metrics:** Calculates real-time Words Per Minute (WPM), accuracy percentage, and elapsed time using `time.perf_counter()`
- **Developer-Friendly Controls:** Supports `Tab` indentation (4 spaces) and `Esc` to load a new snippet instantly
- **Local Leaderboard:** Automatically saves your top 5 runs in `scores.json`

## Project Structure
- `main.py` — Tkinter user interface, live typing engine, and WPM/accuracy calculations
- `snippets.py` — Categorized coding and CS theory practice snippets
- `storage.py` — JSON persistence layer for tracking top 5 personal best scores

## How to Run
Requires Python 3.10+ (uses only built-in standard libraries—no external packages needed):

```bash
git clone [https://github.com/Mubash1rrrrr/python-typing-trainer.git](https://github.com/Mubash1rrrrr/python-typing-trainer.git)
cd python-typing-trainer
python main.py



## Quick Download (Windows — No Python Required)
1. Go to the **[Latest Release](https://github.com/Mubash1rrrrr/python-typing-trainer/releases/latest)** page.
2. Download **`TypingTrainer.zip`** under **Assets** and extract it.
3. Double-click **`TypingTrainer.exe`** to launch the app immediately *(if Windows SmartScreen appears, click **More info → Run anyway**)*.