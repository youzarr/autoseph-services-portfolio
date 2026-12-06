# Dental AI Receptionist

Capture appointment requests when the front desk is busy. A dental practice needs a consistent way to capture calls and follow up.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/dental-receptionist/) · [Download the walkthrough](../../docs/media/dental-receptionist.mp4) · [All projects](../../README.md)

![Animated walkthrough of Dental AI Receptionist](../../docs/media/dental-receptionist.gif)

## Workflow

```mermaid
flowchart LR
    A["Call answered"] --> B["Details captured"]
    B --> C["Handoff created"]
    C --> D["Follow-up queued"]
```

1. **Call answered.** The sample caller asks for a cleaning appointment.
2. **Details captured.** The assistant collects the caller’s name and preferred day.
3. **Handoff created.** The booking request is sent to the reception team.
4. **Follow-up queued.** The workflow records the call for follow-up and reporting.

**Implementation status.** Vapi setup and n8n workflow samples. The walkthrough uses fictional data to illustrate the flow.
