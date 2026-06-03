import re

def analyze_traceback(traceback: str):
    lines = traceback.strip().split('\n')
    
    # Extract error type and message
    error_type = "Unknown Error"
    error_message = ""
    file_info = []
    
    for line in lines:
        # Find error type
        if re.match(r'^[A-Za-z]+Error:', line) or re.match(r'^[A-Za-z]+Exception:', line):
            parts = line.split(':', 1)
            error_type = parts[0].strip()
            error_message = parts[1].strip() if len(parts) > 1 else ""
        
        # Find file references
        if 'File "' in line:
            file_match = re.search(r'File "(.+)", line (\d+)', line)
            if file_match:
                file_info.append({
                    "file": file_match.group(1),
                    "line": file_match.group(2)
                })

    # Determine severity
    high_severity = ['MemoryError', 'SystemError', 'SecurityError', 'DatabaseError']
    medium_severity = ['ValueError', 'TypeError', 'KeyError', 'AttributeError']
    
    if error_type in high_severity:
        severity = "🔴 High"
    elif error_type in medium_severity:
        severity = "🟡 Medium"
    else:
        severity = "🟢 Low"

    # Generate steps to reproduce
    steps = [
        "1. Set up the development environment",
        "2. Run the application",
        f"3. Navigate to the file: {file_info[-1]['file'] if file_info else 'unknown'}",
        f"4. Execute the code at line {file_info[-1]['line'] if file_info else 'unknown'}",
        "5. Observe the error"
    ]

    # Generate suggested fix
    fixes = {
        'KeyError': 'Use `.get()` method or check if key exists with `if key in dict` before accessing.',
        'TypeError': 'Check variable types before operations. Use `type()` or `isinstance()` to validate.',
        'AttributeError': 'Verify the object has this attribute using `hasattr()` before accessing it.',
        'ValueError': 'Validate input data before processing. Add input validation at the entry point.',
        'IndexError': 'Check list/array length before accessing by index.',
        'ImportError': 'Verify the module is installed with `pip install <module_name>`.',
        'FileNotFoundError': 'Check if the file path exists using `os.path.exists()` before opening.',
        'ZeroDivisionError': 'Add a check to ensure the denominator is not zero before dividing.',
    }
    
    suggested_fix = fixes.get(error_type, 'Review the traceback carefully and check the logic at the indicated line.')

    return {
        "error_type": error_type,
        "error_message": error_message,
        "severity": severity,
        "affected_files": file_info,
        "steps_to_reproduce": steps,
        "suggested_fix": suggested_fix,
        "raw_traceback": traceback
    }