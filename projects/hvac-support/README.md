# HVAC Customer Support

Route customer questions and keep staff in control. An office receives routine questions, rescheduling requests and new jobs in the same queue.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/hvac-support/) · [Download the walkthrough](../../docs/media/hvac-support.mp4) · [All projects](../../README.md)

![Animated walkthrough of HVAC Customer Support](../../docs/media/hvac-support.gif)

## Workflow

```mermaid
flowchart LR
    A["Message received"] --> B["Intent identified"]
    B --> C["Staff review"]
    C --> D["Ticket tracked"]
```

1. **Message received.** A customer asks to move tomorrow’s service visit.
2. **Intent identified.** The support workflow recognizes a rescheduling request.
3. **Staff review.** The proposed change is sent to the office for approval.
4. **Ticket tracked.** The customer receives an acknowledgement and the ticket remains visible.

**Implementation status.** Structurally validated n8n workflow. The walkthrough uses fictional data to illustrate the flow.
