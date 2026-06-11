# Intune Device Posture Review Playbook

Use this workflow to produce a consistent device-management posture summary from Intune, Entra ID, and endpoint-security evidence.

## Inputs

- Device compliance state
- Operating system and ownership type
- Last check-in time
- Primary user or department grouping, if appropriate
- Defender risk level, if available
- Conditional Access impact, if available
- Known exclusions, pilots, or temporary exceptions

## Review steps

1. **Segment the fleet**
   - Separate corporate and personal devices.
   - Separate Windows, macOS, iOS/iPadOS, and Android.
   - Identify stale devices before calculating meaningful percentages.

2. **Identify posture gaps**
   - Non-compliant devices
   - Devices with no recent check-in
   - Missing encryption or firewall controls
   - Unsupported OS versions
   - High-risk devices that still appear compliant

3. **Classify risk**
   - **Critical:** high-risk device, active access path, or missing core control
   - **High:** repeated compliance drift or broad policy gap
   - **Medium:** limited-scope drift or stale inventory uncertainty
   - **Low:** isolated configuration cleanup

4. **Create recommendations**
   - Tie every recommendation to the observed evidence.
   - Separate quick wins from policy or architecture changes.
   - Include validation steps so the team can confirm improvement.

## Output format

```text
Executive summary:
- 3-5 bullets focused on business impact

Key findings:
- Finding
- Evidence
- Risk
- Recommended action

Open questions:
- Missing evidence or assumptions to validate
```

