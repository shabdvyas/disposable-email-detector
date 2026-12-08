#!/usr/bin/env python3
"""Disposable Email Detector - flag throwaway email domains (educational/defensive)."""
import argparse
import re
import sys

DISPOSABLE_DOMAINS = {
    "mailinator.com", "10minutemail.com", "guerrillamail.com", "temp-mail.org",
    "yopmail.com", "sharklasers.com", "getnada.com", "tempmail.com", "throwawaymail.com",
    "maildrop.cc", "trashmail.com", "fakeinbox.com", "dispostable.com", "tempinbox.com",
    "mailnesia.com", "mintemail.com", "mytemp.email", "tempail.com", "emailondeck.com",
    "moakt.com", "inboxbear.com", "spamgourmet.com", "grr.la", "dodgit.com",
}

def check(email):
    email = email.strip().lower()
    if not re.match(r"^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$", email):
        return {"email": email, "valid_format": False, "disposable": False,
                "verdict": "INVALID format"}
    domain = email.rsplit("@", 1)[1]
    disposable = domain in DISPOSABLE_DOMAINS
    return {"email": email, "valid_format": True, "domain": domain, "disposable": disposable,
            "verdict": "DISPOSABLE - likely throwaway" if disposable else "OK - not a known disposable domain"}

def main():
    p = argparse.ArgumentParser(description="Check if an email uses a disposable domain.")
    p.add_argument("email", nargs="?", help="Email address to check")
    a = p.parse_args()
    if not a.email:
        p.error("provide an email address")
    r = check(a.email)
    print("Email: %s" % r["email"])
    print("Valid format: %s" % r["valid_format"])
    if r.get("domain"):
        print("Domain: %s" % r["domain"])
        print("Disposable: %s" % r["disposable"])
    print("Verdict: %s" % r["verdict"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
