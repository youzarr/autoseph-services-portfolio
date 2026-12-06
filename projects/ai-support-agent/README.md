# AI Support Agent

Manage routine questions and escalate exceptions. A business wants to respond to common requests while preserving staff visibility.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/ai-support-agent/) · [Download the walkthrough](../../docs/media/ai-support-agent.mp4) · [All projects](../../README.md)

![Animated walkthrough of AI Support Agent](../../docs/media/ai-support-agent.gif)

## Workflow

```mermaid
flowchart LR
    A["Question received"] --> B["Request assessed"]
    B --> C["Response drafted"]
    C --> D["Exception routed"]
```

1. **Question received.** A customer submits a common support question.
2. **Request assessed.** The workflow checks how to handle the request.
3. **Response drafted.** A response is prepared with the available information.
4. **Exception routed.** A request that needs staff attention moves to the review path.

**Implementation status.** n8n workflow sample. The walkthrough uses fictional data to illustrate the flow.
