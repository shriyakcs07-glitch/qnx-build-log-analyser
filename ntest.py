import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).parent
LOG_DIR = BASE_DIR / "samples"
REPORT_FILE = BASE_DIR / "qnx_log_report.txt"
JSON_FILE = BASE_DIR / "results.json"

ERROR_GUIDE = {
    "redefinition": ("Duplicate function or variable name found.", "Rename or remove the duplicate definition."),
    "expected expression": ("Missing value or operand in expression.", "Complete the expression before the semicolon."),
    "expected declaration or statement": ("Unclosed block or missing closing brace '}'.", "Add the matching '}' at the end of the function."),
    "no such file or directory": ("Header file not found or misspelled.", "Check the #include filename and spelling."),
    "expected ')'": ("Missing closing parenthesis ')'.", "Add the missing ')' before the semicolon."),
    "expected ';'": ("Missing semicolon ';' at the end of a statement.", "Add ';' at the end of the previous line."),
    "missing terminating": ("Unclosed string quote '\"'.", "Add the closing '\"' at the end of the string."),
    "undeclared": ("Variable or identifier used before declaration.", "Declare the variable with its data type first."),
    "unknown type name": ("Invalid or misspelled data type.", "Fix the type spelling or include its header."),
    "implicit declaration": ("Function called before being declared.", "Include the proper header or declare the function."),
    "fast_cwd": ("Cygwin FAST_CWD pointer warning on newer Windows.", "Safe to ignore or update Cygwin."),
    "unused variable": ("Variable declared but never used.", "Use the variable or remove its declaration."),
}


def get_explanation_and_guidance(text):
    lower = text.lower()
    for key, (explanation, guidance) in ERROR_GUIDE.items():
        if key in lower:
            return explanation, guidance
    if "error" in lower:
        return "Compiler or build error detected.", "Inspect the highlighted line and fix the syntax."
    if "warning" in lower:
        return "Compiler or system warning detected.", "Review the warning to ensure safe execution."
    return "Build log information entry.", "No action required."


def analyze_log(path):
    entries = []
    gcc_pattern = re.compile(r"^([^:\s]+):(\d+):(?:\d+:)?\s*(fatal error|error|warning):\s*(.+)$", re.IGNORECASE)

    with open(path, "r", errors="replace") as file:
        for line_num, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line or line.startswith("```"):
                continue
            lower = line.lower()

            if "error" in lower:
                severity = "error"
            elif "warning" in lower:
                severity = "warning"
            else:
                severity = "other"

            match = gcc_pattern.match(line)
            source_file = match.group(1) if match else path.name
            code_line = int(match.group(2)) if match else line_num
            clean_msg = match.group(4) if match else line
            explanation, guidance = get_explanation_and_guidance(line)

            entries.append({
                "id": f"{path.stem}-{len(entries)+1}",
                "severity": severity,
                "sourceFile": source_file,
                "source_file": source_file,
                "file": source_file,
                "line": code_line,
                "message": clean_msg,
                "explanation": explanation,
                "cause": explanation,
                "guidance": guidance,
                "nextStep": guidance,
                "next_step": guidance,
                "suggestedNextStep": guidance,
                "fix": guidance,
            })
    return entries


def main():
    all_entries = []
    for log_path in sorted(LOG_DIR.glob("*.log")):
        all_entries.extend(analyze_log(log_path))

    with open(JSON_FILE, "w", encoding="utf-8") as jf:
        json.dump(all_entries, jf, indent=2)

    print(f"Saved {len(all_entries)} entries to {JSON_FILE}")


if __name__ == "__main__":
    main()
