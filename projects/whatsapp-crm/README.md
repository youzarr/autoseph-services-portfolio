# WhatsApp AI & CRM Integration

Connect a WhatsApp conversation to a CRM workflow. A team receives sales questions on WhatsApp and needs a tracked route for follow-up.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/whatsapp-crm/) · [Download the walkthrough](../../docs/media/whatsapp-crm.mp4) · [All projects](../../README.md)

![Animated walkthrough of WhatsApp AI & CRM Integration](../../docs/media/whatsapp-crm.gif)

## Workflow

```mermaid
flowchart LR
    A["Message received"] --> B["Intent classified"]
    B --> C["Lead routed"]
    C --> D["Human handoff"]
```

1. **Message received.** A prospect asks for availability in WhatsApp.
2. **Intent classified.** The workflow identifies a sales enquiry.
3. **Lead routed.** Details move into the lead handling path.
4. **Human handoff.** The sales team receives the context for its reply.

**Implementation status.** n8n workflow sample. The walkthrough uses fictional data to illustrate the flow.
