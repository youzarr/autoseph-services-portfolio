# B2B Sales Enablement

Support a repeatable sales operations process. A sales team needs a more consistent handoff from incoming records to follow-up.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/b2b-sales/) · [Download the walkthrough](../../docs/media/b2b-sales.mp4) · [All projects](../../README.md)

![Animated walkthrough of B2B Sales Enablement](../../docs/media/b2b-sales.gif)

## Workflow

```mermaid
flowchart LR
    A["Sales record received"] --> B["Context prepared"]
    B --> C["Task created"]
    C --> D["Team review"]
```

1. **Sales record received.** A sample prospect record enters the workflow.
2. **Context prepared.** The workflow gathers information for the next step.
3. **Task created.** The next sales action is prepared.
4. **Team review.** The team can review the record and continue the process.

**Implementation status.** n8n workflow sample. The walkthrough uses fictional data to illustrate the flow.
