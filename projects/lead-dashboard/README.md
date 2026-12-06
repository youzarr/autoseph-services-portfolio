# Lead Pipeline Dashboard

Make incoming leads and next actions visible. A service business needs one place to review new leads and track pipeline progress.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/lead-dashboard/) · [Download the walkthrough](../../docs/media/lead-dashboard.mp4) · [All projects](../../README.md)

![Animated walkthrough of Lead Pipeline Dashboard](../../docs/media/lead-dashboard.gif)

## Workflow

```mermaid
flowchart LR
    A["Lead submitted"] --> B["Record visible"]
    B --> C["Stage updated"]
    C --> D["Pipeline reviewed"]
```

1. **Lead submitted.** A sample lead enters the intake flow.
2. **Record visible.** The new entry appears in the lead list.
3. **Stage updated.** The lead moves from new to contacted.
4. **Pipeline reviewed.** The team can review the pipeline and related activity.

**Implementation status.** Next.js prototype. The walkthrough uses fictional data to illustrate the flow.
