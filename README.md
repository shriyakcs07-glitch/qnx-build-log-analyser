# QNX Build Log Analyser

A lightweight developer tool built for **QNX SDP 8.0** that parses `qcc` / GCC compiler build logs, identifies errors and warnings, and displays plain-English causes and actionable fixes in an interactive web dashboard.

## Overview
Debugging compiler errors in QNX C/C++ builds often requires sifting through verbose terminal output. **QNX Build Log Analyser** automates this workflow in two steps:
1. **Python Log Parser (`ntest.py`):** Scans real QNX compiler `.log` files in `samples/`, extracts the source filename, line number, severity (`ERROR`, `WARNING`, `OTHER`), and error message, and maps each issue to a clear **cause** and **suggested fix** in `results.json`.
2. **Web Inspection Dashboard (`index.html`):** Loads `results.json` in any modern browser to display summary metrics, color-coded severity badges, live keyword search, severity filtering, and a print-ready diagnostic report.

## QNX Environment & Toolchain Details
- **QNX Version:** QNX Software Development Platform (SDP) 8.0
- **Compiler / Toolchain:** `qcc` (`gcc_ntox86_64`, GCC 12.2.0 for QNX 8.0)
- **Target Architecture:** `x86_64` (`x86_64-pc-nto-qnx8.0.0`)
- **Host Environment:** Windows 11 + Python 3.x + HTML5 / CSS3 / Vanilla JavaScript

## Project Structure
```text
├── samples/            # Real QNX qcc compiler build logs (.log)
├── ntest.py            # Python parser that generates results.json
├── results.json        # Structured diagnostic output (139 parsed entries)
├── index.html          # Main web dashboard interface
├── script.js           # Client-side JSON loader, search, filter, and print logic
├── style.css           # Responsive dark-mode UI and print stylesheet
├── README.md           # Project documentation and run instructions
└── LICENSE             # MIT Open-Source License
```

## Build & Run Steps

### Step 1: Parse QNX Build Logs
Ensure Python 3 is installed, then run the analyser script from the project root folder:
```bash
python ntest.py
```
This reads all `.log` files inside `samples/` and generates an updated `results.json`.

### Step 2: Open the Web Dashboard
1. Open `index.html` in any web browser (Chrome, Edge, or Firefox).
2. Click the **+ Load analysis JSON** button in the top-right corner.
3. Select `results.json` from the project folder.
4. Use the **Search bar**, **All severities** dropdown, or **Print report** button to inspect or export your build diagnostics.

## License
This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
