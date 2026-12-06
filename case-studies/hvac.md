# HVAC Automation Case Studies

[Back to portfolio](../README.md) · [Full services catalog](../SERVICES.md)

## Missed Call Recovery

**Situation.** Technicians are on jobs and the office misses a call from a prospective customer.

**Workflow.** A missed-call event starts an SMS conversation to collect the service address, issue and urgency. Quiet hours, opt-out and duplicate checks run before outbound messages. A reply stops scheduled follow-up, and urgent requests go to dispatch.

**Walkthrough scenario.** Send two copies of the same missed-call event, then reply after the initial text. Confirm that the duplicate is suppressed and future follow-ups stop.

## Lead Response & Booking

**Situation.** Website enquiries and other lead sources need a consistent response and a realistic appointment time.

**Workflow.** Intake standardizes the request, classifies urgency and routes eligible work to appointment selection. Availability accounts for existing jobs and buffers. A held slot becomes confirmed after the customer replies.

**Walkthrough scenario.** Block the calendar around an existing job, submit a new lead and confirm that the offered slot respects the calendar and buffer. Reply to confirm the hold.

![Illustrative booking concept covering time selection, confirmation, reminders and rescheduling](../assets/04-booking-reminders.png)

## Customer Support & Service Management

**Situation.** Routine questions, new service requests and urgent issues arrive through email, SMS and web chat.

**Workflow.** Intent routing sends new bookings to the scheduling flow while the support assistant looks up policy and job context. Sensitive account or schedule changes require staff approval. Tickets approaching their response deadline trigger an alert.

**Walkthrough scenario.** Submit a routine policy question and a rescheduling request. Review the answer for the first and the staff approval path for the second.

![Illustrative AI chatbot concept covering approved FAQs, qualification and human handoff](../assets/05-ai-chatbot.png)

## Validation

The three workflows and their shared error monitor passed the repository’s local structure check. The scenarios above are designed for a live n8n walkthrough after service credentials and test data are configured.
