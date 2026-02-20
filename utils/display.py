"""
Console display utilities — colors, banners, phase headers.
"""

from pathlib import Path


# ANSI colour codes
CYAN    = "\033[96m"
GREEN   = "\033[92m"
YELLOW  = "\033[93m"
MAGENTA = "\033[95m"
BOLD    = "\033[1m"
RESET   = "\033[0m"


def print_banner():
    banner = f"""
{CYAN}{BOLD}
╔══════════════════════════════════════════════════════╗
║          🎮  AGENTIC GAME-BUILDER AI  🎮             ║
║                                                      ║
║   Clarify  ──►  Plan  ──►  Build  ──►  Play!         ║
╚══════════════════════════════════════════════════════╝
{RESET}"""
    print(banner)


def print_phase(number: int, title: str):
    line = "═" * 54
    print(f"\n{MAGENTA}{BOLD}╔{line}╗")
    print(f"║  PHASE {number}: {title:<44} ║")
    print(f"╚{line}╝{RESET}\n")


def print_info(msg: str):
    print(f"  {CYAN}{msg}{RESET}")


def print_success(output_dir: Path):
    line = "─" * 52
    print(f"\n{GREEN}{BOLD}")
    print(f"  ┌{line}┐")
    print(f"  │  ✅  GAME GENERATED SUCCESSFULLY!                │")
    print(f"  ├{line}┤")
    print(f"  │  📁  Output folder: {str(output_dir):<31}│")
    print(f"  │                                                  │")
    print(f"  │  To play:  open {str(output_dir)}/index.html  │")
    print(f"  │            (in any modern browser)              │")
    print(f"  └{line}┘")
    print(f"{RESET}")
