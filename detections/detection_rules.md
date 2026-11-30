# Detection rule notebook (training-only)

## Rule 1 — Repeated authentication failures
**Logic:** group AUTH/FAILURE events by username and source IP; alert on 5 or more failures in a short window.
**Tuning:** validate whether failures are from one user, one host, shared NAT, VPN gateway or a known password manager/service.
**False-positive possibilities:** mistyped password, stale credentials, scripted legitimate service.
**Escalation evidence:** timestamps, user, source, target host, successful login after failures, identity-provider logs.

## Rule 2 — Success after repeated failures
**Logic:** repeated failures followed by success for same account/source in the event window.
**Caution:** this is suspicious context, not proof of compromise. Verify whether the login is expected and correlate MFA/device/location signals if available.

## Rule 3 — Unusual process execution
**Logic:** process event contains encoded-command indicator or unknown executable from a user-writable path.
**Caution:** administrators and deployment tools can legitimately use scripting. Validate parent process, signer, hash, user, change ticket and endpoint telemetry.

## Rule 4 — Unusual outbound connection
**Logic:** endpoint connects to a training IOC or unexpected destination/port.
**Caution:** IP reputation alone is not proof. Check destination ownership, DNS, process-to-connection mapping, proxy/firewall logs and business context.

## Rule 5 — Correlated endpoint sequence
**Logic:** repeated authentication failures, suspicious process execution and unusual outbound network connection on the same endpoint/user within a short time.
**Triage:** raise priority for investigation; preserve evidence and follow the organisation's escalation/containment playbook. Do not perform destructive actions on a real system without authorisation.
