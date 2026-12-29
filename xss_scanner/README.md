# Reflected XSS Scanner
Python 3.8+, no extra packages. For your own lab apps and DVWA only.

## Try it
Terminal 1: `python test_app.py`
Terminal 2: `python scanner.py http://127.0.0.1:8002/`

## DVWA (local, security = low)
Log in, copy the PHPSESSID cookie from browser dev tools, then:
`python scanner.py "http://127.0.0.1/vulnerabilities/xss_r/" --cookie "PHPSESSID=YOURS; security=low" --max-pages 1`

(Add your DVWA folder to the path if it has one, e.g. /DVWA/vulnerabilities/xss_r/.)

## Options
`--threads 4`, `--rate 5` (requests/second), `--max-pages 30`, `--post`

## Output
`scan.log`, `report.md`, `report.json`

## How it works
Crawls the site, injects uniquely marked harmless probes and checks whether they come back unencoded. It does not test stored or DOM XSS.

## Limits
Targets outside loopback/private addresses are refused. Redirects are not followed, JavaScript is not run,
and password forms and logout/setup pages are skipped. Findings can be false positives, and a clean
result does not prove an app is safe.

## Fix
Encode output for its context and add a Content Security Policy.
