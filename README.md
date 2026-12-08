# Disposable Email Detector

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-CLI-lightgrey)

Checks whether an email address uses a known disposable/throwaway domain.

## Features

- Checks an email against a list of known disposable domains
- Validates the email format first
- Clear OK / DISPOSABLE / INVALID verdict
- Fast, offline and dependency-free

## How to Run

```bash
python3 disposable_email_detector.py --help
```

```bash
python3 disposable_email_detector.py user@mailinator.com
python3 disposable_email_detector.py shabdvyas9@gmail.com
```

## Example Output

```
Email: user@mailinator.com
Valid format: True
Domain: mailinator.com
Disposable: True
Verdict: DISPOSABLE - likely throwaway
```

## Author

**Shabd Vyas** — Junior AI Engineer
