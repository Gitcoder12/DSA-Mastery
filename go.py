"""Small standard-library command runner for DSA-Mastery."""
import argparse
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description="DSA-Mastery commands")
    parser.add_argument("command", nargs="?", default="help", choices=["help", "setup", "run", "test", "check"])
    args = parser.parse_args()
    if args.command == "help":
        parser.print_help()
        print("\nrun = demonstrate binary search, BFS, and Dijkstra")
    elif args.command == "setup":
        subprocess.check_call([sys.executable, "-m", "venv", ".venv"])
        print("Environment created. No third-party packages are required.")
    elif args.command == "run":
        from dsa_mastery.algorithms import binary_search, breadth_first_search, dijkstra
        print("Binary search:", binary_search([1, 3, 5, 7], 5))
        print("BFS:", breadth_first_search({"A": ["B", "C"], "B": ["D"], "C": [], "D": []}, "A"))
        print("Dijkstra:", dijkstra({"A": [("B", 4), ("C", 1)], "B": [("D", 1)], "C": [("B", 2)], "D": []}, "A"))
    elif args.command == "test":
        subprocess.check_call([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"])
    elif args.command == "check":
        subprocess.check_call([sys.executable, "-m", "compileall", "-q", "dsa_mastery", "tests", "go.py"])
        print("Syntax check passed.")


if __name__ == "__main__":
    main()
