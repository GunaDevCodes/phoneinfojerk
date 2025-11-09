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
