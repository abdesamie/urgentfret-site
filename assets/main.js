const menuToggle = document.querySelector('.menu-toggle');
const navLinks = document.querySelector('.nav-links');

if (menuToggle && navLinks) {
  menuToggle.addEventListener('click', () => {
    const open = navLinks.classList.toggle('open');
    menuToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  navLinks.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', () => {
      navLinks.classList.remove('open');
      menuToggle.setAttribute('aria-expanded', 'false');
    });
  });
}

const params = new URLSearchParams(window.location.search);
const prefill = { from: params.get('from'), to: params.get('to') };
if (prefill.from || prefill.to) {
  const from = document.querySelector('[data-field="from"]');
  const to = document.querySelector('[data-field="to"]');
  if (from && prefill.from) from.value = prefill.from;
  if (to && prefill.to) to.value = prefill.to;
}

document.querySelectorAll('form[data-urgent-form]').forEach((form) => {
  form.addEventListener('submit', async (event) => {
    const endpoint = form.getAttribute('action');
    if (!endpoint || endpoint.includes('YOUR_FORM_ID')) {
      return;
    }
    event.preventDefault();
    const button = form.querySelector('button[type="submit"]');
    const success = form.parentElement.querySelector('.success');
    button.disabled = true;
    try {
      const response = await fetch(endpoint, {
        method: 'POST',
        body: new FormData(form),
        headers: { Accept: 'application/json' },
      });
      if (response.ok) {
        form.reset();
        if (success) success.style.display = 'block';
      } else {
        alert(form.dataset.errorMessage || 'Error');
      }
    } catch (error) {
      alert(form.dataset.errorMessage || 'Error');
    } finally {
      button.disabled = false;
    }
  });
});
