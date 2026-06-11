# Sample Device Posture Summary

## Executive summary

The sample fleet shows generally healthy baseline controls, but three areas need review: non-compliant devices, stale device check-ins, and devices where compliance status does not align with endpoint risk. One Windows device is marked compliant while also showing high Defender risk and an unsupported OS, which should be investigated before relying on compliance status alone.

## High-priority findings

| Finding | Evidence | Suggested action |
|---|---|---|
| Compliance and risk mismatch | `WIN-003` is compliant but high risk and unsupported | Review compliance policy coverage and Defender risk integration |
| Missing encryption | `WIN-002` is non-compliant and encryption is false | Confirm BitLocker policy assignment and remediation status |
| Stale check-in | `WIN-003` last checked in 45 days ago | Validate whether the device is active, retired, or stale inventory |

## Open questions

- Are high-risk compliant devices blocked by Conditional Access?
- Are personal devices in scope for the same baseline controls?
- Are stale devices excluded from reporting metrics?

