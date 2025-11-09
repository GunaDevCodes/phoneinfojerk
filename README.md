# phoneinfojerk — Ethical Phone Intelligence (offline-first)

**phoneinfojerk** is an ethical, offline-first phone intelligence toolkit.  
It focuses on **public and legal** data only (local formatting, carrier, timezone, number type, and optional API lookups when you supply API keys).  
**Always get written permission** to investigate numbers you do not own.

---

## Quick features
- Parses and validates phone numbers (E.164 formatting)
- Shows international, national formats and region
- Detects number type (mobile, fixed-line, toll-free, premium, VOIP)
- Carrier name (when available)
- Timezone(s) for the number
- Heuristic risk score (local-only guidance)
- Optional external lookups (Numverify, Twilio) **only if you provide API keys**

---

## Installation (Termux / Linux / macOS)
```bash
# clone
git clone https://github.com/GunaDevCodes/phoneinfojerk.git
cd phoneinfojerk

# make installer executable and run
chmod +x gen.sh
bash gen.sh

---

## Usage Instructions

### Basic offline/local analysis
```bash
# Analyze an Indian number locally
phoneinfojerk "+919876543210" -r IN

phoneinfojerk "+919876543210" -r IN -o report.json
cat report.json

# Set your API keys
export NUMVERIFY_KEY="your_numverify_key"
export TWILIO_SID="your_twilio_sid"
export TWILIO_TOKEN="your_twilio_token"

# Run online lookup
phoneinfojerk "+919876543210" -r IN --external
