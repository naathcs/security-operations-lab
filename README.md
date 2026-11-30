# Security Operations & IT Investigation Lab — 30 Days

**Primary target:** SOC Analyst Tier 1 / Junior Security Analyst  
**Secondary target:** IT Support, Application Support, IT Operations, Systems Support and junior technical analyst roles.

This is a defensive, log-analysis and troubleshooting portfolio using synthetic data. It does not require attacking systems, scanning third-party networks, deploying malware or handling real credentials.

## Outcomes
By Day 30, aim to demonstrate:
- Python fundamentals, functions, OOP, CSV/JSON processing, exceptions and automation.
- SQL/PostgreSQL installation, schema design, filtering, joins, aggregation, subqueries and safe parameterized queries.
- Security event triage, authentication analysis, event correlation, timeline building, detection logic, false-positive reasoning and incident documentation.
- TCP/IP, DNS, DHCP, ARP, routing, TCP/UDP, ports, TLS and practical macOS network diagnostics.
- Basic Git/GitHub workflow and a documented portfolio project.

## Daily rhythm — 6+ hours
| Block | Time | Output |
|---|---:|---|
| Concepts and notes | 90 min | concise learning notes |
| Python or SQL lab | 90 min | working script/query |
| Break | 30 min | — |
| SOC / network investigation | 120 min | evidence-based investigation |
| Testing and troubleshooting | 60 min | reproducible results |
| Interview practice and GitHub | 60 min | written answer + commit |

Use the extra time for debugging and explaining your reasoning, not collecting certificates or rushing through topics.

## Installation — macOS

### 1. Homebrew
Install Homebrew from https://brew.sh/ if needed. Verify:
```bash
brew --version
```

### 2. Python, Git and PostgreSQL
```bash
brew update
brew install python git postgresql@16
python3 --version
git --version
psql --version
```

If `psql` is not found, add Homebrew's PostgreSQL binary path. Apple Silicon commonly uses:
```bash
echo 'export PATH="/opt/homebrew/opt/postgresql@16/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```
For Intel Macs, use `brew --prefix postgresql@16` and add the returned `bin` directory.

### 3. Start PostgreSQL and create the lab database
```bash
brew services start postgresql@16
whoami
createdb soc_lab
psql -d soc_lab -f sql/01_schema.sql
psql -d soc_lab -f sql/02_seed.sql
psql -d soc_lab -c 'SELECT COUNT(*) FROM security_events;'
```
Expected count: 30 synthetic events. If `createdb` fails, inspect `brew services list` and Homebrew's PostgreSQL setup guidance. Do not guess passwords or weaken authentication settings.

### 4. Python virtual environment and packages
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```
Edit `.env`; set `DB_USER` to the local PostgreSQL role (often the output of `whoami`). Leave password blank only if your local setup uses passwordless local authentication. Never commit `.env`.

Test:
```bash
python src/check_db.py
python src/analyze_events.py
```

### 5. GitHub
```bash
git init
git add .
git commit -m "Initial security operations lab"
```
Create an empty GitHub repository and add its remote using GitHub's instructions. Push regularly. Do not commit `.env`, credentials, real logs, or personal data.

## Repository map
- `data/`: synthetic security events, assets and training IOC reference.
- `sql/`: schema, seed data and investigation/detection queries.
- `src/`: Python analysis and database connectivity.
- `detections/`: detection rule notebook and tuning notes.
- `network/`: TCP/IP concepts and macOS network exercises.
- `incidents/`: incident briefs.
- `deliverables/`: daily notes and case studies.

## 30-day daily labs

### Week 1 — Python foundations and security log handling

**Day 1 — Setup, Python and CSV**
- Install the environment above.
- Read `data/security_events.csv` with `csv.DictReader`.
- Print event count, unique hosts, unique users and severity counts.
- Add a CLI prompt to search by hostname.
- Acceptance: unknown host returns a clear no-results message.

**Day 2 — Data types, conditions and loops**
- Categorise events by severity.
- Print only `high` and `critical` events.
- Count authentication failures by user.
- Acceptance: output counts match a manual check of the CSV.

**Day 3 — Functions and reusable analysis**
- Implement `load_events()`, `count_by_severity(events)`, `failed_logons(events)` and `filter_by_host(events, hostname)`.
- Add test inputs for empty data, unknown host and mixed event types.
- Acceptance: functions return data; they do not just print it.

**Day 4 — Dictionaries, sets and event correlation**
- Group events by username and by hostname.
- Identify users with at least three failed authentication events.
- Build a timeline for `WS-FIN-01`.
- Acceptance: each finding cites event IDs and timestamps.

**Day 5 — OOP**
- Create `SecurityEvent`, `Asset` and `Alert` classes.
- Convert CSV dictionaries to objects.
- Add `to_summary()` methods.
- Acceptance: class responsibilities are clear; avoid unnecessary inheritance.

**Day 6 — JSON, exceptions and data quality**
- Export high-severity events to JSON.
- Handle missing file, malformed row and invalid timestamp safely.
- Produce a rejected-records file with reasons.
- Acceptance: one malformed record does not silently corrupt the report.

**Day 7 — First SOC triage**
- Investigate SOC-01 from `incidents/scenarios.md`.
- Build timeline, evidence table, hypotheses and next-step list.
- Do not assert account compromise without corroboration.
- Acceptance: write `deliverables/soc01_auth_triage.md` using the case-study template.

### Week 2 — SQL and security event investigation

**Day 8 — PostgreSQL installation and schema**
- Load schema and seed data.
- Inspect tables with `\\dt` and `\\d security_events`.
- Explain primary keys, types, constraints and indexes.
- Acceptance: 30 events and 5 assets loaded.

**Day 9 — SQL basics**
- SELECT, WHERE, ORDER BY, LIMIT, DISTINCT, LIKE and NULL.
- Query high-severity events, distinct hosts and missing/unknown context.
- Acceptance: save queries and short explanations.

**Day 10 — Aggregation**
- GROUP BY, COUNT, MIN, MAX, HAVING.
- Count failures by username/source IP.
- Find busiest hosts and event types.
- Acceptance: query result matches Python's count for the same criteria.

**Day 11 — JOINs**
- Join events to assets.
- Add department/platform context to high-severity events.
- Compare INNER JOIN and LEFT JOIN.
- Acceptance: explain which events may be lost by an INNER JOIN.

**Day 12 — CTEs, subqueries and time correlation**
- Use a CTE to find repeated failures followed by a success.
- Calculate first/last seen and event interval.
- Create a timeline query for one user.
- Acceptance: explain the correlation window and its limitations.

**Day 13 — Detection queries**
- Complete `sql/03_detection_queries.sql`.
- Tune threshold for repeated failures (test 3, 5 and 8).
- Compare results and discuss false positives.
- Acceptance: document why a threshold is a heuristic, not proof.

**Day 14 — Python + PostgreSQL**
- Run `python src/check_db.py`.
- Implement parameterized queries using `psycopg`.
- Retrieve suspicious events and export a CSV triage queue.
- Acceptance: database credentials are in `.env`, not source code.

### Week 3 — TCP/IP, networking and endpoint investigation

**Day 15 — TCP/IP model and encapsulation**
- Learn link, internet, transport and application layers.
- Map Ethernet/Wi-Fi, IP, TCP/UDP, DNS and HTTPS to layers.
- Draw a packet journey from laptop to HTTPS website.
- Acceptance: explain encapsulation and where routing occurs.

**Day 16 — IPv4 addressing and subnetting**
- Learn private/public ranges, CIDR, subnet mask, network/broadcast/host.
- Use Python `ipaddress` to inspect supplied IPs.
- Practise `/24`, `/25`, `/26` examples and identify network/usable range.
- Acceptance: explain why `10.10.10.21` is private and what a `/24` means.

**Day 17 — TCP vs UDP and ports**
- Learn TCP three-way handshake, sequence/ACK, retransmission, flow control; UDP datagrams.
- Research common ports: 22, 53, 80, 123, 443, 445, 3389.
- Explain why a port number alone cannot prove the application or maliciousness.
- Acceptance: explain SYN, SYN-ACK, ACK and one UDP use case.

**Day 18 — DNS, DHCP, ARP and gateway**
- Learn DNS A/AAAA/CNAME, DHCP lease, ARP resolution and default gateway.
- Run `scutil --dns`, `networksetup -listallhardwareports`, `arp -a`, `route -n get default`, `dig example.com`.
- Acceptance: document your own network values without publishing sensitive details.

**Day 19 — macOS network troubleshooting**
Run and interpret:
```bash
ifconfig
netstat -rn
ping -c 4 1.1.1.1
nslookup example.com
dig example.com
curl -I https://example.com
traceroute example.com
```
- Create a decision tree: no IP; gateway unreachable; public IP works but DNS fails; DNS works but HTTPS fails.
- Acceptance: for every command, explain what it tests and what it does not prove.

**Day 20 — TLS, HTTP and packet analysis**
- Learn TLS handshake/certificates, HTTP methods and status codes.
- Use `curl -v https://example.com` to observe DNS, TCP and TLS stages.
- Optional: install Wireshark from its official site; capture your own DNS lookup and HTTPS connection only where authorised.
- Acceptance: identify DNS query/response and TCP handshake in a permitted capture; do not attempt to decrypt others' traffic.

**Day 21 — Network incident case**
- Investigate SOC-04: user can reach a public IP but cannot resolve internal application hostname.
- Consider VPN split DNS, resolver, search domain, cache and application availability.
- Acceptance: produce a fault-isolation report and user-facing update.

### Week 4 — SOC detection, Python automation and portfolio

**Day 22 — Detection engineering basics**
- Read `detections/detection_rules.md`.
- Implement rule logic for repeated failures, success after failures and unusual process events.
- Document data source, detection logic, severity, false positives and triage steps.
- Acceptance: each rule is testable against supplied data.

**Day 23 — Correlation and timeline**
- Correlate auth, process, DNS and network events by host/user/time.
- Investigate SOC-02.
- Create an event timeline and evidence gap list.
- Acceptance: distinguish observed facts from hypotheses.

**Day 24 — Python triage automation**
- Extend `src/analyze_events.py`.
- Export alert candidates to CSV with event IDs, user, host, first/last seen, count and suggested priority.
- Add exception handling and unit tests.
- Acceptance: deterministic output and no credentials or secrets in logs.

**Day 25 — SQL for SOC and general IT**
- Write queries for failed logons, top talkers, high-severity host activity, recurring application incidents and department breakdown.
- Save at least 15 useful queries in a documented SQL notebook.
- Acceptance: explain each query and one limitation.

**Day 26 — Incident handling and escalation**
- Practise triage lifecycle: prepare, identify, analyse, contain, eradicate, recover and lessons learned (adapt to organisation policy).
- Investigate SOC-05 or IT-08.
- Write an escalation note with scope, impact, evidence, confidence and recommended next action.
- Acceptance: no unsupported root-cause claims; no unauthorised containment actions.

**Day 27 — SQL/Python for application support**
- Investigate IT-06 and IT-07.
- Use SQL joins/aggregations and Python reconciliation to find repeated application incidents or missing references.
- Acceptance: create a report understandable to a non-technical stakeholder.

**Day 28 — GitHub and security hygiene**
- Review `.gitignore`, `.env`, commit history and README.
- Add tests, screenshots of terminal outputs (redact personal network details), sample query outputs and architecture diagram.
- Acceptance: repository can be cloned without exposing credentials or private information.

**Day 29 — Full SOC investigation simulation**
- Choose SOC-01 or SOC-02.
- Work from initial alert to triage, correlation, timeline, false-positive assessment, escalation recommendation and closure rationale.
- Acceptance: a complete case study with reproducible SQL/Python evidence.

**Day 30 — Final portfolio and interview simulation**
- Re-run all setup steps from a clean environment or document them precisely.
- Run Python scripts and SQL queries.
- Complete README, case studies and detection notebook.
- Practise explaining one investigation in 5 minutes and answering 10 technical questions.
- Acceptance: another person can understand the project and reproduce key findings from the README.

## Portfolio deliverables
1. GitHub repository with clear installation and run instructions.
2. Synthetic security event dataset and asset inventory.
3. PostgreSQL schema, seed data and at least 15–20 investigation queries.
4. Python scripts for parsing, filtering, correlation and triage CSV export.
5. Detection rule notebook with false-positive considerations.
6. TCP/IP/network troubleshooting notes and macOS command evidence.
7. Three incident case studies: authentication, endpoint/process/network and business/application support.
8. Test cases, learning log and screenshots/output samples.
9. A concise project demo (3–5 minutes, optional).

## Interview question bank
- What is the role of a SOC Tier 1 analyst?
- How do you triage an alert when context is incomplete?
- What is the difference between an event, alert and incident?
- How would you investigate repeated failed logins?
- Why is a successful login after failures worth reviewing?
- What is a false positive? How do you tune a detection?
- What evidence would you collect before escalating suspicious PowerShell?
- Explain TCP's three-way handshake.
- TCP vs UDP: what are the practical differences?
- What does DNS do? How would you investigate a DNS failure?
- What is a default gateway?
- Explain private IPv4 addresses and CIDR.
- What does HTTPS add over HTTP?
- How would you find repeated events in SQL?
- Explain INNER JOIN vs LEFT JOIN.
- How would Python automate alert triage?
- How do you protect credentials in a GitHub project?
- How do you distinguish a symptom from a confirmed root cause?

## Honest résumé / LinkedIn wording after completion
**Security Operations & IT Investigation Lab — Personal Project**  
Developed a Python and PostgreSQL lab to analyse synthetic authentication, endpoint and network events. Created SQL queries and Python scripts for event filtering, correlation and triage reporting; documented TCP/IP troubleshooting exercises, detection logic, false-positive considerations and incident case studies.

Only list technologies and features you have personally implemented and can explain. This project is evidence of practical learning, not paid SOC experience.

## Official resources
- Homebrew: https://brew.sh/
- Python tutorial: https://docs.python.org/3/tutorial/
- Python `csv`: https://docs.python.org/3/library/csv.html
- Python `ipaddress`: https://docs.python.org/3/library/ipaddress.html
- PostgreSQL tutorial: https://www.postgresql.org/docs/current/tutorial.html
- Psycopg 3: https://www.psycopg.org/psycopg3/docs/
- Wireshark: https://www.wireshark.org/docs/
- GitHub Docs: https://docs.github.com/
- NIST incident handling publication: https://csrc.nist.gov/pubs/sp/800/61/r2/final
