"""
Command-line interface for phoneinfojerk.
"""

import argparse
from .core import analyze_number, report_to_json

def main():
    parser = argparse.ArgumentParser(prog="phoneinfojerk", description="Ethical phone intelligence (offline-first).")
    parser.add_argument("number", help="Phone number to analyze (in any common format).")
    parser.add_argument("-r", "--region", help="Default region/country code (e.g. US, IN). Optional.", default=None)
    parser.add_argument("-e", "--external", action="store_true", help="Enable external lookups (requires API keys set in environment).")
    parser.add_argument("-o", "--output", help="Write JSON report to file instead of printing (path).")
    args = parser.parse_args()

    report = analyze_number(args.number, default_region=args.region, enable_external=args.external)
    out = report_to_json(report)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"Saved JSON report to {args.output}")
    else:
        print(out)

if __name__ == "__main__":
    main()
