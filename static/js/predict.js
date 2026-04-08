// predict.js — Prediction page logic

// ── DOM refs ──
const citySelect     = document.getElementById('city');
const localitySelect = document.getElementById('locality');
const areaInput      = document.getElementById('area');
const bhkInput       = document.getElementById('bhk');
const bathroomInput  = document.getElementById('bathroom');
const form           = document.getElementById('predictForm');
const submitBtn      = document.getElementById('submitBtn');
const btnText        = submitBtn.querySelector('.btn-text');
const btnLoader      = document.getElementById('btnLoader');

const resultEmpty    = document.getElementById('resultEmpty');
const resultCard     = document.getElementById('resultCard');
const errorCard      = document.getElementById('errorCard');
const errorMsg       = document.getElementById('errorMsg');

// Result fields
const resultPrice    = document.getElementById('resultPrice');
const resultSub      = document.getElementById('resultSub');
const resultDetails  = document.getElementById('resultDetails');
const pricePerSqft   = document.getElementById('pricePerSqft');
const priceLakhs     = document.getElementById('priceLakhs');
const priceCrores    = document.getElementById('priceCrores');

// ── Stepper buttons ──
document.querySelectorAll('.step-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const action = btn.dataset.action;
    const input  = document.getElementById(btn.dataset.target);
    const min    = parseInt(input.min);
    const max    = parseInt(input.max);
    let val      = parseInt(input.value);

    if (action === 'inc' && val < max) input.value = val + 1;
    if (action === 'dec' && val > min) input.value = val - 1;
  });
});

// ── Dynamic locality loading ──
citySelect.addEventListener('change', async () => {
  const city = citySelect.value;
  localitySelect.innerHTML = '<option value="">Loading…</option>';
  localitySelect.disabled = true;

  if (!city) {
    localitySelect.innerHTML = '<option value="">— Select city first —</option>';
    return;
  }

  try {
    const res  = await fetch(`/api/localities?city=${encodeURIComponent(city)}`);
    const data = await res.json();
    localitySelect.innerHTML = '<option value="">— Select a locality —</option>';

    data.localities.forEach(loc => {
      const opt = document.createElement('option');
      opt.value = loc;
      opt.textContent = loc;
      localitySelect.appendChild(opt);
    });

    localitySelect.disabled = false;
  } catch (err) {
    localitySelect.innerHTML = '<option value="">Failed to load — try again</option>';
    console.error('Locality fetch failed:', err);
  }
});

// ── Field validation ──
function validate() {
  let valid = true;

  const setErr = (id, msg) => {
    document.getElementById(id + '-error').textContent = msg;
    if (msg) valid = false;
  };

  setErr('city',     citySelect.value     ? '' : 'Please select a city.');
  setErr('locality', localitySelect.value ? '' : 'Please select a locality.');

  const area = parseFloat(areaInput.value);
  if (!area || area <= 0)         setErr('area', 'Enter a valid area (> 0 sq ft).');
  else if (area > 50000)          setErr('area', 'Area seems too large (max 50,000 sq ft).');
  else                            setErr('area', '');

  const bhk = parseInt(bhkInput.value);
  setErr('bhk', (bhk >= 1 && bhk <= 10) ? '' : 'BHK must be between 1–10.');

  const bath = parseInt(bathroomInput.value);
  setErr('bathroom', (bath >= 1 && bath <= 10) ? '' : 'Bathrooms must be between 1–10.');

  return valid;
}

// ── Loading state ──
function setLoading(loading) {
  if (loading) {
    btnText.classList.add('hidden');
    btnLoader.classList.remove('hidden');
    submitBtn.disabled = true;
  } else {
    btnText.classList.remove('hidden');
    btnLoader.classList.add('hidden');
    submitBtn.disabled = false;
  }
}

// ── Show result ──
function showResult(data) {
  resultEmpty.classList.add('hidden');
  errorCard.classList.add('hidden');
  resultCard.classList.remove('hidden');

  resultPrice.textContent = `₹ ${data.price_formatted}`;
  resultSub.textContent   = `${data.locality}, ${data.city}`;
  resultDetails.textContent =
    `${data.area} sq ft · ${data.bhk} BHK · ${data.bathroom} Bath`;

  const ppsf = Math.round(data.price / data.area);
  pricePerSqft.textContent = `₹ ${ppsf.toLocaleString('en-IN')} / sq ft`;
  priceLakhs.textContent   = `₹ ${data.price_lakhs.toLocaleString('en-IN')} L`;
  priceCrores.textContent  = `₹ ${data.price_crores.toLocaleString('en-IN')} Cr`;
}

// ── Show error ──
function showError(msg) {
  resultEmpty.classList.add('hidden');
  resultCard.classList.add('hidden');
  errorCard.classList.remove('hidden');
  errorMsg.textContent = msg;
}

// ── Form submit ──
form.addEventListener('submit', async (e) => {
  e.preventDefault();
  if (!validate()) return;

  setLoading(true);

  const payload = {
    city:     citySelect.value,
    locality: localitySelect.value,
    area:     parseFloat(areaInput.value),
    bhk:      parseInt(bhkInput.value),
    bathroom: parseInt(bathroomInput.value)
  };

  try {
    const res  = await fetch('/predict_price', {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify(payload)
    });
    const data = await res.json();

    if (!res.ok || data.error) {
      showError(data.error || 'Prediction failed. Please try again.');
    } else {
      showResult(data);
    }
  } catch (err) {
    showError('Network error — could not reach the server. Is Flask running?');
    console.error(err);
  } finally {
    setLoading(false);
  }
});