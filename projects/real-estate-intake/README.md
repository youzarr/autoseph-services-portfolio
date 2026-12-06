# Real Estate Lead Intake

Organize new property enquiries for agent follow-up. Agents need a clear handoff when a prospect submits a property enquiry.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/real-estate-intake/) · [Download the walkthrough](../../docs/media/real-estate-intake.mp4) · [All projects](../../README.md)

![Animated walkthrough of Real Estate Lead Intake](../../docs/media/real-estate-intake.gif)

## Workflow

```mermaid
flowchart LR
    A["Enquiry submitted"] --> B["Details captured"]
    B --> C["Lead routed"]
    C --> D["Agent review"]
```

1. **Enquiry submitted.** A prospect sends an enquiry about a listing.
2. **Details captured.** The intake records the enquiry and contact details.
3. **Lead routed.** The enquiry moves through the lead workflow.
4. **Agent review.** The agent sees the context for the next step.

**Implementation status.** n8n workflow sample. The walkthrough uses fictional data to illustrate the flow.
