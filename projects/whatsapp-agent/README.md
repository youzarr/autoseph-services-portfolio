# WhatsApp AI Assistant

Give inbound WhatsApp messages a consistent path. An inbound message can be a routine question or a request for a person.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/whatsapp-agent/) · [Download the walkthrough](../../docs/media/whatsapp-agent.mp4) · [All projects](../../README.md)

![Animated walkthrough of WhatsApp AI Assistant](../../docs/media/whatsapp-agent.gif)

## Workflow

```mermaid
flowchart LR
    A["Chat started"] --> B["Intent checked"]
    B --> C["Reply prepared"]
    C --> D["Handoff requested"]
```

1. **Chat started.** A visitor asks what the service covers.
2. **Intent checked.** The assistant reads the question and identifies the topic.
3. **Reply prepared.** The assistant prepares a response for the conversation.
4. **Handoff requested.** A request for a person is flagged for the team.

**Implementation status.** n8n workflow sample. The walkthrough uses fictional data to illustrate the flow.
