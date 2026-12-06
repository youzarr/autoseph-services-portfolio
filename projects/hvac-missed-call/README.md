# HVAC Missed Call Recovery

Turn an unanswered call into a conversation. An HVAC team is out on jobs and an inbound call goes unanswered.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/hvac-missed-call/) · [Download the walkthrough](../../docs/media/hvac-missed-call.mp4) · [All projects](../../README.md)

![Animated walkthrough of HVAC Missed Call Recovery](../../docs/media/hvac-missed-call.gif)

## Workflow

```mermaid
flowchart LR
    A["Missed call"] --> B["SMS reply"]
    B --> C["Lead captured"]
    C --> D["Dispatch notified"]
```

1. **Missed call.** An inbound call goes to voicemail.
2. **SMS reply.** The caller receives a text asking what they need.
3. **Lead captured.** The caller replies with their address and a cooling issue.
4. **Dispatch notified.** A lead record is logged and scheduled follow-ups stop.

**Implementation status.** Structurally validated n8n workflow. The walkthrough uses fictional data to illustrate the flow.
