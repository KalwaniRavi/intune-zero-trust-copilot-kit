# Zero Trust Workshop Flow for Device Management

This workshop flow helps endpoint and security teams review device readiness through a Zero Trust lens.

## Workshop goals

- Confirm whether only healthy, known, managed devices can access sensitive resources.
- Identify where device compliance and endpoint risk signals disagree.
- Convert findings into prioritized remediation actions.

## Agenda

| Section | Time | Outcome |
|---|---:|---|
| Context and scope | 10 min | Agree on device platforms, user groups, and protected apps |
| Current-state evidence | 20 min | Review Intune, Entra, and Defender signals |
| Risk scenarios | 20 min | Discuss stale, unmanaged, non-compliant, and high-risk devices |
| Control mapping | 20 min | Map gaps to Intune, Conditional Access, and Defender controls |
| Action plan | 20 min | Assign owners, next steps, and validation checks |

## Evidence checklist

- Intune compliance policy coverage
- Configuration profile coverage
- Device check-in freshness
- Platform enrollment method
- Defender risk level
- Conditional Access grant controls
- Exclusion groups and break-glass accounts
- Privileged user device posture

## LLM-assisted facilitation prompt

Use the templates in `prompts/` to summarize the evidence and generate workshop questions. Always review the output before sharing it outside the team.

