
import sys

# ANSI Colors
RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
CYAN = "\033[36m"
GRAY = "\033[90m"

def print_header():
    print(f"\n{BOLD}{CYAN}⚡ QuickServeCLI{RESET} {GRAY}v1.0.0{RESET}")
    print(f"{GRAY}────────────────────────────────────────{RESET}")

def print_kv(key, value, color=RESET):
    print(f"{BOLD}{key.ljust(15)}:{RESET} {color}{value}{RESET}")

def info(msg):
    print(f"{BLUE}ℹ{RESET} {msg}")

def success(msg):
    print(f"{GREEN}✔{RESET} {msg}")

def warn(msg):
    print(f"{YELLOW}⚠{RESET} {msg}")

def error(msg, exit_code=1):
    print(f"{RED}✖ Error:{RESET} {msg}")
    if exit_code:
        sys.exit(exit_code)
