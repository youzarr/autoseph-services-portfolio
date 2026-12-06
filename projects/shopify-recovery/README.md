# Shopify Cart Recovery

Follow up on an abandoned checkout. A shopper leaves a cart before completing checkout.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/shopify-recovery/) · [Download the walkthrough](../../docs/media/shopify-recovery.mp4) · [All projects](../../README.md)

![Animated walkthrough of Shopify Cart Recovery](../../docs/media/shopify-recovery.gif)

## Workflow

```mermaid
flowchart LR
    A["Cart abandoned"] --> B["Recovery triggered"]
    B --> C["Email prepared"]
    C --> D["Next action logged"]
```

1. **Cart abandoned.** A sample shopper leaves before payment.
2. **Recovery triggered.** The event starts the AI-assisted recovery workflow.
3. **Email prepared.** A follow-up message is prepared for the shopper.
4. **Next action logged.** The recovery attempt is available for review.

**Implementation status.** n8n workflow and email sample. The walkthrough uses fictional data to illustrate the flow.
