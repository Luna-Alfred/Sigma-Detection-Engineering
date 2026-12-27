# Sigma Detection Engineering: Failed RDP Logon

## Objective
Create and test a Sigma rule that identifies failed Windows Remote Desktop (RDP) logon attempts.

## Detection logic
The rule matches Windows Security events where:
- `EventID` is `4625` (failed logon).
- `LogonType` is `10` (remote interactive logon).

Both conditions must be true for an event to match.

## Project contents
- `rules/failed-rdp-logon.yml` — Sigma detection rule.
- `tests/sample_events.json` — four illustrative Windows event records.
- `tests/test_rule.py` — small Python test harness that checks the rule's two selection conditions against the sample records.

## Run the tests
Python 3 is required. From this project folder, run:

```bash
python tests/test_rule.py
```

Expected result:
- `failed_rdp_logon`: MATCH
- `failed_local_logon`: NO MATCH
- `successful_rdp_logon`: NO MATCH
- `failed_network_logon`: NO MATCH

Expected summary: 4 events tested, 1 match, 3 non-matches.

## Test results and interpretation
The test harness produces one match out of four sample records. The failed RDP event matches because it has Event ID 4625 and logon type 10. The other three records fail one or both conditions.

**Testing limitation:** These are synthetic examples, not logs collected from a live Windows host. The Python test harness checks the selection logic; it is not a Sigma backend or a substitute for validating the rule with a Sigma command-line tool or SIEM.

## False-positive considerations and tuning
A legitimate user may mistype a password, use an expired password, or encounter a remote-access configuration issue. These can create failed RDP events without malicious activity.

Before suppressing anything:
1. Review the source IP, target account, host, time, and surrounding authentication events.
2. Confirm whether the source host and account are approved for remote access.
3. Avoid broad exclusions such as excluding all failures from internal IP ranges.
4. If repeated failures are the concern, build a separate correlation detection that groups failures by source IP or account over a defined time window. Do not treat a single failed attempt as proof of brute force.

A practical improvement is to enrich alerts with source IP, target username, destination host, and nearby successful logons. Exclusions should be narrow, documented, and periodically reviewed.

## What this demonstrates
- Reading and applying Windows Security event fields.
- Writing a basic Sigma detection rule.
- Testing match and non-match scenarios.
- Recognising benign causes of alerts.
- Identifying safe next steps for false-positive reduction.

## Scope
This is a beginner portfolio demonstration using synthetic data. It does not claim live endpoint monitoring, SIEM deployment, threat confirmation, or production validation.
