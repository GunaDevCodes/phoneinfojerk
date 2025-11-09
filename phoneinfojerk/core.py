"""
phoneinfojerk.core
Ethical phone intelligence functions (offline-first).
Uses `phonenumbers` for parsing, formatting, carrier & timezone info.
Optional integrations (Numverify/Twilio/other) only executed when user supplies API keys.
"""

from dataclasses import dataclass, asdict
import os
import json
import requests
import phonenumbers
from phonenumbers import geocoder, carrier, timezone as ph_tz
from dotenv import load_dotenv

load_dotenv()  # loads .env if present

NUMVERIFY_KEY = os.getenv("NUMVERIFY_KEY")
TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_TOKEN = os.getenv("TWILIO_TOKEN")

@dataclass
class PhoneReport:
    raw_input: str
    e164: str | None = None
    international: str | None = None
    national: str | None = None
    country: str | None = None
    region: str | None = None
    possible: bool | None = None
    valid: bool | None = None
    number_type: str | None = None
    carrier: str | None = None
    timezones: list | None = None
    risk_score: int | None = None
    notes: list | None = None
    external: dict | None = None

def _safe_parse(number_str: str, default_region: str | None = None):
    try:
        if default_region:
            return phonenumbers.parse(number_str, default_region)
        else:
            return phonenumbers.parse(number_str)
    except Exception:
        return None

def analyze_number(number_str: str, default_region: str | None = None, enable_external: bool = False) -> PhoneReport:
    notes = []
    parsed = _safe_parse(number_str, default_region)
    report = PhoneReport(raw_input=number_str, notes=[])

    if not parsed:
        report.notes = [f"Could not parse number: {number_str}"]
        report.risk_score = 50
        return report

    report.possible = phonenumbers.is_possible_number(parsed)
    report.valid = phonenumbers.is_valid_number(parsed)
    try:
        report.e164 = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
        report.international = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
        report.national = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL)
    except Exception:
        pass

    try:
        report.country = phonenumbers.region_code_for_number(parsed)
        report.region = geocoder.description_for_number(parsed, "en") or None
    except Exception:
        report.country = None
        report.region = None

    try:
        nt = phonenumbers.number_type(parsed)
        report.number_type = phonenumbers.PhoneNumberType.Name(nt)
    except Exception:
        report.number_type = None

    try:
        c = carrier.name_for_number(parsed, "en") or None
        report.carrier = c if c else None
    except Exception:
        report.carrier = None

    try:
        t = ph_tz.time_zones_for_number(parsed)
        report.timezones = list(t) if t else None
    except Exception:
        report.timezones = None

    score = 0
    if not report.valid:
        score += 40
        notes.append("Number is not valid per libphonenumbers.")
    if report.number_type and report.number_type.upper() in ("PREMIUM_RATE", "VOIP", "TOLL_FREE"):
        score += 20
        notes.append(f"Number type: {report.number_type}. May be premium/VOIP/toll.")
    if not report.carrier:
        score += 10
        notes.append("Carrier could not be determined locally.")
    if report.e164 and len(report.e164) < 9:
        score += 5

    report.risk_score = min(max(score, 0), 100)
    report.notes = notes

    external_results = {}
    if enable_external:
        if NUMVERIFY_KEY:
            try:
                url = f"http://apilayer.net/api/validate?access_key={NUMVERIFY_KEY}&number={report.e164 or number_str}"
                r = requests.get(url, timeout=10)
                external_results["numverify"] = r.json()
            except Exception as e:
                external_results["numverify_error"] = str(e)
        if TWILIO_SID and TWILIO_TOKEN:
            try:
                tw_url = f"https://lookups.twilio.com/v1/PhoneNumbers/{report.e164 or number_str}"
                r = requests.get(tw_url, auth=(TWILIO_SID, TWILIO_TOKEN), timeout=10)
                external_results["twilio"] = r.json()
            except Exception as e:
                external_results["twilio_error"] = str(e)

    report.external = external_results if external_results else None

    return report

def report_to_json(report: PhoneReport, indent: int = 2):
    return json.dumps(asdict(report), indent=indent, ensure_ascii=False)
