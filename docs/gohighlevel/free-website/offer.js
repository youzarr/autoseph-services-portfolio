'use strict';
const brief = document.getElementById('brief-form');
if (brief) {
 const result = document.getElementById('brief-result');
 const message = document.getElementById('brief-text');
 const status = document.getElementById('copy-status');
 brief.addEventListener('submit', event => {
  event.preventDefault();
  const data = new FormData(brief);
  message.value = 'Hi, I’m interested in the free website offer.\n\nBusiness: '+data.get('business').trim()+'\nPrimary service: '+data.get('service').trim()+'\nGoal: '+data.get('action');
  status.textContent = '';
  result.hidden = false;
  message.focus();
 });
 document.getElementById('copy-brief').addEventListener('click', async () => {
  try { await navigator.clipboard.writeText(message.value); status.textContent = 'Copied. Paste it into your conversation with Autoseph.'; }
  catch { message.focus(); message.select(); status.textContent = 'The brief is selected. Copy it manually.'; }
 });
}
const sample = document.getElementById('sample-form');
if (sample) sample.addEventListener('submit', event => {
 event.preventDefault(); document.getElementById('sample-result').textContent = 'Demo complete. This is the confirmation your customer would see. No enquiry was sent.';
});
