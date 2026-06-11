# Security Copilot Prompt: Device Risk Triage

Use this prompt when you have grounded device posture evidence and need a concise triage summary.

```text
You are helping an endpoint security team triage device-management posture.

Use only the evidence below. Do not invent missing data.

Evidence:
{{DEVICE_POSTURE_EVIDENCE}}

Task:
1. Summarize the top device-risk patterns.
2. Identify devices or cohorts needing immediate attention.
3. Explain where compliance and endpoint-risk signals disagree.
4. Recommend next actions mapped to Intune, Defender for Endpoint, or Conditional Access.
5. List open questions where more evidence is required.

Output format:
- Executive summary
- High-priority findings
- Recommended actions
- Open questions
```

## Review checklist

- Does every claim reference evidence?
- Are unknowns clearly marked?
- Are recommendations actionable by an Intune or security administrator?
- Is sensitive user or customer information removed before sharing?

