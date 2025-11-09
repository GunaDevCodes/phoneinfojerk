#!/usr/bin/env bash
set -e

echo "== phoneinfojerk installer (Termux-friendly) =="
if ! command -v python3 >/dev/null 2>&1; then
  echo "[*] python3 not found. Installing..."
  pkg update -y
  pkg install -y python
fi

python3 -m pip install --upgrade pip setuptools wheel
python3 -m pip install -r requirements.txt

if [ -f "setup.py" ]; then
  echo "[*] Installing phoneinfojerk as console script..."
  python3 -m pip install -e .
fi

echo
echo "Installation complete. Example usage:"
echo "  phoneinfojerk \"+14155552671\" -r US"
echo "  phoneinfojerk \"+919876543210\" -r IN --external"
echo
echo "Important: External lookups require API keys in environment or a .env file"
echo "See .env.example for details."

