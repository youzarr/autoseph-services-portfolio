# Brokerage Lead Automation

Give incoming brokerage enquiries a consistent route. A brokerage team needs a repeatable way to handle new leads.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/brokerage-crm/) · [Download the walkthrough](../../docs/media/brokerage-crm.mp4) · [All projects](../../README.md)

![Animated walkthrough of Brokerage Lead Automation](../../docs/media/brokerage-crm.gif)

## Workflow

```mermaid
flowchart LR
    A["Enquiry received"] --> B["Record prepared"]
    B --> C["Lead routed"]
    C --> D["Next step visible"]
```

1. **Enquiry received.** A synthetic brokerage lead starts the workflow.
2. **Record prepared.** Contact details are mapped for pipeline handling.
3. **Lead routed.** The record follows the appropriate automation path.
4. **Next step visible.** The team can see the context for follow-up.

**Implementation status.** n8n workflow sample. The walkthrough uses fictional data to illustrate the flow.
