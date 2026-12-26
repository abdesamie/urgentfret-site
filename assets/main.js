const MESSAGES = {
  fr: {
    verified: 'Adresse vérifiée',
    select: 'Sélectionnez une adresse dans la liste pour la vérifier.',
    none: 'Aucune adresse trouvée. Précisez la rue, le numéro et la ville.',
    required: 'Veuillez sélectionner une adresse valide dans la liste.',
  },
  en: {
    verified: 'Address verified',
    select: 'Select an address from the list to verify it.',
    none: 'No address found. Please add the street, number and city.',
    required: 'Please select a valid address from the list.',
  },
  es: {
    verified: 'Dirección verificada',
    select: 'Seleccione una dirección de la lista para verificarla.',
    none: 'No se encontró ninguna dirección. Indique la calle, el número y la ciudad.',
    required: 'Seleccione una dirección válida de la lista.',
  },
};

const LANG = (document.documentElement.lang || 'en').slice(0, 2);
const MSG = MESSAGES[LANG] || MESSAGES.en;

function setupAddress(input) {
  const block = input.closest('[data-address-field]');
  const list = block.querySelector('.suggestions');
  const status = block.querySelector('.address-status');
  const verified = block.querySelector('[data-verified]');
  const coords = block.querySelector('[data-coords]');
  const display = block.querySelector('[data-display]');
  let timer;
  let controller;

  function reset() {
    verified.value = '';
    coords.value = '';
    display.value = '';
    status.textContent = '';
  }

  function render(items) {
    list.innerHTML = '';
    if (!items.length) {
      list.hidden = true;
      status.textContent = MSG.none;
      return;
    }
    items.forEach((item) => {
      const li = document.createElement('li');
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = item.display_name;
      button.addEventListener('click', () => choose(item));
      li.appendChild(button);
      list.appendChild(li);
    });
    list.hidden = false;
  }

  function choose(item) {
    input.value = item.display_name;
    display.value = item.display_name;
    coords.value = `${item.lat},${item.lon}`;
    verified.value = 'yes';
    status.textContent = MSG.verified;
    list.hidden = true;
  }

  async function search(query) {
    if (controller) controller.abort();
    controller = new AbortController();
    try {
      const url = `https://nominatim.openstreetmap.org/search?format=jsonv2&addressdetails=1&limit=5&countrycodes=ma,es,fr,be,de&accept-language=${LANG}&q=${encodeURIComponent(query)}`;
      const response = await fetch(url, { signal: controller.signal, headers: { Accept: 'application/json' } });
      render(await response.json());
    } catch (error) {
      if (error.name !== 'AbortError') status.textContent = MSG.select;
    }
  }

  input.addEventListener('input', () => {
    reset();
    clearTimeout(timer);
    const query = input.value.trim();
    if (query.length < 4) {
      list.hidden = true;
      list.innerHTML = '';
      return;
    }
    status.textContent = MSG.select;
    timer = setTimeout(() => search(query), 500);
  });
}

document.querySelectorAll('input[data-address]').forEach(setupAddress);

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
['from', 'to'].forEach((key) => {
  const input = document.querySelector(`input[data-address][data-field="${key}"]`);
  if (input && prefill[key]) {
    input.value = prefill[key];
    input.dispatchEvent(new Event('input'));
  }
});

document.querySelectorAll('form[data-urgent-form]').forEach((form) => {
  form.addEventListener('submit', async (event) => {
    const unverified = [...form.querySelectorAll('input[data-address]')].find(
      (input) => input.closest('[data-address-field]').querySelector('[data-verified]').value !== 'yes'
    );
    if (unverified) {
      event.preventDefault();
      const status = unverified.closest('[data-address-field]').querySelector('.address-status');
      status.textContent = MSG.required;
      unverified.focus();
      return;
    }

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
        form.querySelectorAll('.address-status').forEach((node) => { node.textContent = ''; });
        if (success) success.style.display = 'block';
        if (window.__gaLoaded && typeof window.gtag === 'function') {
          window.gtag('event', 'generate_lead', { form_language: LANG });
        }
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
