-- Q1: Review high-severity events
SELECT event_time, event_type, host, username, source_ip, action, details
FROM security_events
WHERE severity IN ('high','critical')
ORDER BY event_time;

-- Q2: Count failed authentication attempts by user and source
SELECT username, source_ip, COUNT(*) AS failures,
       MIN(event_time) AS first_seen, MAX(event_time) AS last_seen
FROM security_events
WHERE event_type = 'AUTH' AND action = 'FAILURE'
GROUP BY username, source_ip
HAVING COUNT(*) >= 3
ORDER BY failures DESC;

-- Q3: Successful login after repeated failures (correlate same user/source)
WITH failures AS (
  SELECT username, source_ip, COUNT(*) AS failure_count, MAX(event_time) AS last_failure
  FROM security_events
  WHERE event_type='AUTH' AND action='FAILURE'
  GROUP BY username, source_ip
  HAVING COUNT(*) >= 3
)
SELECT f.username, f.source_ip, f.failure_count, f.last_failure, s.event_time AS success_time
FROM failures f
JOIN security_events s
  ON s.username=f.username AND s.source_ip=f.source_ip
 AND s.event_type='AUTH' AND s.action='SUCCESS'
 AND s.event_time > f.last_failure
ORDER BY s.event_time;

-- Q4: Process execution events that merit analyst review
SELECT * FROM security_events
WHERE event_type='PROCESS'
  AND (details ILIKE '%encoded%' OR details ILIKE '%unknown.exe%')
ORDER BY event_time;

-- Q5: Outbound network events to training IOC list
SELECT e.event_time, e.host, e.username, e.source_ip, e.details, i.description, i.training_risk
FROM security_events e
JOIN (VALUES
 ('203.0.113.77'::inet, 'Synthetic suspicious destination', 'high'),
 ('198.51.100.88'::inet, 'Synthetic external source', 'medium')
) AS i(ip_address, description, training_risk)
ON e.details LIKE '%' || i.ip_address::text || '%'
WHERE e.event_type='NETWORK'
ORDER BY e.event_time;

-- Q6: Events by type and severity
SELECT event_type, severity, COUNT(*) AS event_count
FROM security_events
GROUP BY event_type, severity
ORDER BY event_type, severity;

-- Q7: Asset context for high severity events
SELECT e.event_id, e.event_time, e.host, a.department, a.platform,
       e.username, e.details, e.severity
FROM security_events e
LEFT JOIN assets a ON a.hostname=e.host
WHERE e.severity='high'
ORDER BY e.event_time;

-- Q8: Timeline for one host
SELECT event_time, event_type, action, source_ip, details
FROM security_events
WHERE host='WS-FIN-01'
ORDER BY event_time;

-- Q9: Count activity per source IP
SELECT source_ip, COUNT(*) AS event_count,
       COUNT(*) FILTER (WHERE action='FAILURE') AS failed_auth_count
FROM security_events
GROUP BY source_ip
ORDER BY event_count DESC;

-- Q10: Analyst triage queue example
SELECT event_id, event_time, host, username, details, severity,
CASE
 WHEN severity='critical' THEN 'P1 - immediate escalation'
 WHEN severity='high' THEN 'P2 - investigate promptly'
 WHEN severity='medium' THEN 'P3 - validate context'
 ELSE 'P4 - informational'
END AS suggested_triage
FROM security_events
WHERE severity <> 'low'
ORDER BY CASE severity WHEN 'critical' THEN 1 WHEN 'high' THEN 2 WHEN 'medium' THEN 3 ELSE 4 END,
event_time;
