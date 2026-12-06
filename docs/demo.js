const events = Array.from(document.querySelectorAll('[data-event]'));
const position = document.querySelector('#position');
const label = document.querySelector('#event-title');
const message = document.querySelector('#event-message');
const next = document.querySelector('#next');
let active = -1;
function render() {
  for (const [index, event] of events.entries()) {
    event.classList.toggle('active', index === active);
    if (index === active) event.setAttribute('aria-current', 'step');
    else event.removeAttribute('aria-current');
  }
  position.textContent = active === -1 ? 'Ready' : 'Step ' + (active + 1) + ' of ' + events.length;
  label.textContent = active === -1 ? 'Sample event ready' : events[active].querySelector('strong').textContent;
  message.textContent = active === -1 ? 'Start the simulation to see the first event.' : events[active].querySelector('p').textContent;
  next.disabled = active === events.length - 1;
  next.textContent = active === -1 ? 'Start demo' : next.disabled ? 'Demo complete' : 'Next event';
}
next.addEventListener('click', () => { active += 1; render(); });
document.querySelector('#reset').addEventListener('click', () => { active = -1; render(); next.focus(); });
render();
