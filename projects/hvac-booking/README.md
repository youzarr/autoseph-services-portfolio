# HVAC Lead Response & Booking

Move a qualified enquiry to a confirmed appointment. Enquiries arrive from different sources and the office has to check the service calendar.

[Try the interactive demo or watch the video](https://youzarr.github.io/autoseph-services-portfolio/hvac-booking/) · [Download the walkthrough](../../docs/media/hvac-booking.mp4) · [All projects](../../README.md)

![Animated walkthrough of HVAC Lead Response & Booking](../../docs/media/hvac-booking.gif)

## Workflow

```mermaid
flowchart LR
    A["New enquiry"] --> B["Availability checked"]
    B --> C["Slot offered"]
    C --> D["Booking confirmed"]
```

1. **New enquiry.** A website form submits a repair request.
2. **Availability checked.** The workflow checks the service calendar and drive-time buffer.
3. **Slot offered.** An available appointment is held and offered by text.
4. **Booking confirmed.** The customer replies YES and the hold becomes a booking.

**Implementation status.** Structurally validated n8n workflow. The walkthrough uses fictional data to illustrate the flow.
