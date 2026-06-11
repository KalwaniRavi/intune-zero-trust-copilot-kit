# Intune Zero Trust Copilot Kit

Practical playbooks and prompt patterns for using LLMs to reason over Microsoft Intune device posture, Conditional Access signals, endpoint risk, and Zero Trust readiness.

This repository is intentionally lightweight: it focuses on repeatable analysis workflows, review templates, and safe prompt engineering rather than a large application. The goal is to help security and endpoint teams turn raw device-management signals into clearer decisions.

## What this project covers

- Intune device compliance and configuration posture reviews
- Zero Trust workshop-style evidence collection
- Security Copilot prompt patterns for endpoint investigation
- Device-risk triage using structured LLM prompts
- Executive-ready summaries for device-management findings
- A small local analyzer script for sample posture data

## Why this is useful

Endpoint and identity data often lives across multiple systems: Intune, Entra ID, Defender for Endpoint, Conditional Access, and ticketing notes. LLMs can help summarize and correlate that context, but only when the prompts are specific, grounded, and safe.

This kit provides reusable patterns for:

1. Separating evidence from assumptions.
2. Producing consistent risk summaries.
3. Asking follow-up questions when data is incomplete.
4. Turning technical posture findings into action-oriented recommendations.
5. Avoiding overclaiming when the source data is partial.

## Repository structure

| Path | Purpose |
|---|---|
| `playbooks/` | Human-readable workflows for Intune, Zero Trust, and endpoint security reviews |
| `prompts/` | Prompt templates for LLM-assisted analysis |
| `examples/` | Sample non-sensitive posture data and example output |
| `scripts/` | Small utility script for local sample-data analysis |

## Quick start

Clone the repo and run the sample analyzer:

```powershell
python .\scripts\posture_summary.py .\examples\sample-device-posture.csv
```

Then try one of the prompt templates in `prompts/` using the generated summary as grounded context.

## Example use cases

- Prepare for a Zero Trust workshop focused on device posture.
- Summarize Intune compliance drift for an engineering review.
- Triage a fleet where devices are compliant but still presenting high endpoint risk.
- Draft a customer-safe executive summary from technical evidence.
- Build a repeatable Security Copilot prompt library for endpoint management scenarios.

## Safety principles

- Do not paste secrets, tenant IDs, user identifiers, or confidential customer data into public LLM tools.
- Keep raw evidence separate from interpretation.
- Mark unknowns explicitly.
- Prefer recommendations that reference observable controls.
- Treat LLM output as a draft that requires human review.

## Suggested topics

`intune`, `zero-trust`, `security-copilot`, `device-management`, `endpoint-security`, `llm`, `prompt-engineering`, `microsoft-security`

