# Setup Instructions

# 🚀 Two Ways to Run the Project

You can choose **one of the following methods**:

* ✅ **Option A — Fully Automated (Recommended):**
* ✅ **Option B — Manual Setup (Terminal only):**

Both are fully described below.

# ✅ OPTION A — FULLY AUTOMATED SETUP (Recommended)

**Simply double-click:** `bootstrap.bat`

This will automatically:

1. Download and install `uv.exe` **inside your project folder**
2. Create a virtual environment `.venv` (with Python downloaded locally)
3. Install all dependencies (`uv sync`)
4. **Automatically launch the application.**
   But afterwards whenever you need to run the program. **Simply double-click:** `run.bat`.

After this finishes, your project will look like:
```
ai-gallery-cleaner/
├── uv.exe
├── .venv/
├── bootstrap.bat
├── run.bat
└── (rest of your project files)
```

**Important:**
> In the above method, you **do NOT need to install Python or UV system-wide** — the script will download everything locally inside the project.
> This application uses **Tkinter** for its GUI, which will work automatically with the downloaded Python inside `.venv`.


# ✅ OPTION B — MANUAL SETUP (Terminal Only)

## Prerequisites: (If you want manual setup)
* Python 3.13 or later
* UV package manager [https://github.com/astral-sh/uv]

## System Dependencies (Tkinter)
This application uses **Tkinter** for its GUI, which is a **system-level dependency** that cannot be installed via pip or uv.

### macOS (Homebrew)
```bash
# If using Homebrew Python (check with: which python3)
brew install python-tk@3.13
```

### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install python3-tk
```

### Fedora/RHEL
```bash
sudo dnf install python3-tkinter
```

### Windows
Tkinter is included by default with the official Python installer from python.org.

## Follow the below steps:
### 1. Create Virtual Environment
```bash
uv venv --python 3.13
```

### 2. Activate Virtual Environment

**macOS/Linux:**
```bash
source .venv/bin/activate
```

**Windows (PowerShell / CMD):**
```cmd
.venv\Scripts\activate
```

### 3. Install Dependencies
```bash
uv sync
```

### 4. Run the Application
```bash
python -m app.service
```

# Project Structure
```
ai-gallery-cleaner/
├── app/
│   ├── __init__.py
│   ├── service.py             # Main entry point
│   ├── core/
│   │   ├── __init__.py
│   │   ├── models.py          # ML models and embeddings
│   │   ├── quality.py         # Quality scoring utilities
│   │   ├── grouping.py        # Duplicate grouping logic
│   │   └── file_ops.py        # File operations (move, restore)
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── app.py             # Main UI application
│   │   ├── components.py      # UI components
│   │   ├── animations.py
│   │   └── styles.py          # UI styling constants
│   └── config/
│       ├── __init__.py
│       └── settings.py        # Configuration and constants
├── pyproject.toml
├── .gitignore
├── bootstrap.bat        # Automated first-time setup
├── run.bat              # Run app after first setup
├── lint.sh
├── QUICKSTART_UI.md
├── SETUP.md
├── README.md
```

# Troubleshooting

## UV Not Found (Manual Setup)
Install UV:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Python Version Issues
Check your Python version:

```bash
python --version
```

If needed, create a venv with a Python 3.13+ version:
```bash
uv venv --python 3.13
```

Then activate and run:
```bash
uv sync
```

## TensorFlow Installation Issues
On Apple Silicon Macs:
```bash
uv pip install tensorflow-macos tensorflow-metal
```

## Module Not Found Errors
Ensure virtual environment is activated and dependencies installed:
```bash
source .venv/bin/activate  # macOS/Linux
# OR
.venv\Scripts\activate     # Windows

uv sync
```

## ModuleNotFoundError: No module named '_tkinter'
This means Tkinter is not installed at the system level. See the **Prerequisites** section at the top for installation instructions based on your OS.

**Quick fix for macOS with Homebrew:**
```bash
brew install python-tk@3.13
```

# Configuration
Edit `app/config/settings.py` to customize:

* Image target size for embeddings
* Quality scoring weights
* UI colors and dimensions
* Threshold ranges

# Development
Install development dependencies:
```bash
uv sync --extra dev
```

### Code Quality Tools (Ruff)
**Ruff** is integrated for both linting and formatting (fast, modern Python linter):

**Quick Commands:**
```bash
# Run everything (fix + format + check)
./lint.sh

# Or manually:
ruff format app/              # Format code
ruff check app/ --fix         # Lint and auto-fix issues
ruff check app/               # Check without fixing
```

**Individual Commands:**
```bash
./lint.sh check    # Just check (no changes)
./lint.sh fix      # Auto-fix linting issues
./lint.sh format   # Format code
./lint.sh all      # Run everything (default)
```

## Add New Dependencies
```bash
uv add package-name
```

## Summary — Which file should you run?

| Scenario                             | What to run         |
| ------------------------------------ | ------------------- |
| **First time / New PC / No `.venv`** | `bootstrap.bat`     |
| **Every time after setup**           | `run.bat`           |
| **If you prefer terminal only**      | Follow **Option B** |

**End of SETUP.md**
