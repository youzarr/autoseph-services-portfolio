# Multi-Channel Lead Router

Standardize leads before the team responds. Leads from several channels arrive with different fields and formats.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/lead-router/) · [Download the walkthrough](../../docs/media/lead-router.mp4) · [All projects](../../README.md)

![Animated walkthrough of Multi-Channel Lead Router](../../docs/media/lead-router.gif)

## Workflow

```mermaid
flowchart LR
    A["Lead received"] --> B["Fields normalized"]
    B --> C["Lead routed"]
    C --> D["Owner notified"]
```

1. **Lead received.** A sample enquiry comes from an intake channel.
2. **Fields normalized.** The workflow maps the record to common lead fields.
3. **Lead routed.** The record moves to its follow-up path.
4. **Owner notified.** The assigned team receives the lead context.

**Implementation status.** n8n workflow sample. The walkthrough uses fictional data to illustrate the flow.
