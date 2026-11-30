# SOC / IT incident scenarios — fictional training data

## SOC-01 — Password guessing followed by successful VPN login
**Evidence:** repeated failures for `giovana.martins` from `198.51.100.88`, then a successful VPN login.
**Tasks:** build a timeline; calculate failure count and interval; decide what additional identity/MFA/device context is needed; draft escalation note.
**Do not conclude:** successful login proves account compromise.
**Deliverable:** triage report with severity rationale, confidence, false-positive hypotheses and next steps.

## SOC-02 — Suspicious PowerShell and outbound connection
**Evidence:** encoded-command flag, unusual outbound port 8443, unknown executable from Downloads on WS-FIN-01.
**Tasks:** correlate by host/user/time; identify process and network evidence gaps; explain safe containment/escalation considerations.
**Do not do:** run suspicious commands or download malware. This is a log-analysis exercise only.
**Deliverable:** event timeline and detection-rule proposal.

## SOC-03 — Repeated failures with a legitimate explanation
**Evidence:** two failed logons followed by success for a Finance user.
**Tasks:** compare with SOC-01; explain why thresholds and context matter; identify false-positive risks.
**Deliverable:** alert tuning note.

## SOC-04 — Endpoint cannot resolve internal service
**Evidence to simulate:** user can ping a known IP but cannot resolve internal application hostname.
**Tasks:** reason through DNS, resolver configuration, suffix/search domain, VPN split DNS, local cache and service availability.
**Deliverable:** network troubleshooting decision tree and user update.

## SOC-05 — Unusual outbound traffic
**Evidence:** endpoint connects to a destination and port not seen in baseline.
**Tasks:** determine what logs and asset context are missing; discuss DNS, process mapping, proxy/firewall records, destination ownership and change approvals.
**Deliverable:** investigation plan; do not claim maliciousness from port/IP alone.

## IT-06 — Corporate application slow for Finance
**Evidence:** multiple tickets from one department at similar times.
**Tasks:** use SQL to group events/tickets by department, category and time; separate scope, symptoms and root cause.
**Deliverable:** operational report suitable for Application Support.

## IT-07 — Purchase order complete, invoice reference missing
**Evidence:** procurement workflow record is complete but finance reference is blank.
**Tasks:** map handoff, compare records, use SQL and Python to flag discrepancy.
**Deliverable:** business-systems investigation with evidence and qualified conclusion.

## IT-08 — Database connection failure
**Evidence:** Python tool cannot connect to PostgreSQL.
**Tasks:** verify service, host, port, database, role, credentials, environment variables and logs in safe order.
**Deliverable:** troubleshooting checklist. Never put credentials in logs or Git.
