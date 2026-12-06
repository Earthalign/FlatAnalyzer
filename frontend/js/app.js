const state = {
  cities: [],
  currentCity: null,
  chartType: 'line',
  searchRequestId: 0,
  filters: {
    market: 'secondary',
    price_type: '',
    year_from: '',
    year_to: '',
  },
};

document.addEventListener('DOMContentLoaded', initialize);

async function initialize() {
  populateYearSelects();
  setupInputListeners();

  try {
    state.cities = await Api.getCities();
    renderCityGrid();
    populateCompareSelects();
  } catch (error) {
    console.error('Nie udało się pobrać listy miast:', error);
    showToast('Nie udało się pobrać listy miast.', 'error');
  }
}

function populateYearSelects() {
  const firstYear = 2000;
  const lastYear = new Date().getFullYear();
  const years = Array.from(
    { length: lastYear - firstYear + 1 },
    (_, index) => firstYear + index,
  );

  for (const [id, filterName] of [
    ['yearFrom', 'year_from'],
    ['yearTo', 'year_to'],
  ]) {
    const select = document.getElementById(id);
    select.innerHTML = '<option value="">Wszystkie lata</option>' +
      years.map((year) => `<option value="${year}">${year}</option>`).join('');
    select.addEventListener('change', () => {
      state.filters[filterName] = select.value;
      if (state.currentCity) doSearch();
    });
  }
}

function renderCityGrid() {
  const grid = document.getElementById('cityGrid');
  if (!grid || !state.cities.length) return;

  grid.innerHTML = state.cities.map((city) => `
    <button class="city-pill" onclick="searchCity('${city.slug}', '${city.display}')">
      <i class="fas fa-city" aria-hidden="true"></i>
      ${city.display}
    </button>
  `).join('');
}

function populateCompareSelects() {
  const firstSelect = document.getElementById('compareCity1');
  const secondSelect = document.getElementById('compareCity2');
  if (!firstSelect || !secondSelect) return;

  const options = state.cities
    .map((city) => `<option value="${city.slug}">${city.display}</option>`)
    .join('');
  firstSelect.innerHTML = options;
  secondSelect.innerHTML = options;

  if (state.cities.length > 1) secondSelect.selectedIndex = 1;
}

function setupInputListeners() {
  const input = document.getElementById('cityInput');
  const suggestions = document.getElementById('autocompleteList');

  input.addEventListener('input', () => {
    const query = normalizeCityName(input.value);
    if (!query) {
      suggestions.classList.remove('open');
      return;
    }

    const matches = state.cities.filter((city) =>
      normalizeCityName(city.display).includes(query) ||
      normalizeCityName(city.slug).includes(query)
    );
    if (!matches.length) {
      suggestions.classList.remove('open');
      return;
    }

    suggestions.innerHTML = matches.slice(0, 8).map((city) => `
      <div class="autocomplete-item" onclick="selectCity('${city.slug}', '${city.display}')">
        <i class="fas fa-map-marker-alt city-icon" aria-hidden="true"></i>
        ${city.display}
      </div>
    `).join('');
    suggestions.classList.add('open');
  });

  input.addEventListener('keydown', (event) => {
    if (event.key === 'Enter') {
      suggestions.classList.remove('open');
      doSearch();
    } else if (event.key === 'Escape') {
      suggestions.classList.remove('open');
    }
  });

  document.addEventListener('click', (event) => {
    if (!event.target.closest('#searchPanel')) {
      suggestions.classList.remove('open');
    }
  });
}

function normalizeCityName(value) {
  return value
    .trim()
    .toLocaleLowerCase('pl-PL')
    .replace(/ł/g, 'l')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '');
}

function selectCity(slug, display) {
  searchCity(slug, display);
}

function searchCity(slug, display) {
  document.getElementById('cityInput').value = display;
  document.getElementById('autocompleteList').classList.remove('open');
  state.currentCity = slug;
  doSearch();
}

function setFilter(filterName, value, button) {
  state.filters[filterName] = value;
  document.querySelectorAll(`[data-filter="${filterName}"]`)
    .forEach((item) => item.classList.remove('active'));
  button.classList.add('active');

  if (state.currentCity) doSearch();
}

function findCity(input) {
  const query = normalizeCityName(input);
  return state.cities.find((city) =>
    normalizeCityName(city.display) === query ||
    normalizeCityName(city.slug) === query
  ) || state.cities.find((city) =>
    normalizeCityName(city.display).includes(query) ||
    normalizeCityName(city.slug).includes(query)
  );
}

async function doSearch() {
  const requestId = ++state.searchRequestId;
  const input = document.getElementById('cityInput').value.trim();
  if (!input) {
    showError('Wybierz miasto', 'Wpisz nazwę miasta lub wybierz je z listy.');
    return;
  }

  if (
    state.filters.year_from &&
    state.filters.year_to &&
    Number(state.filters.year_from) > Number(state.filters.year_to)
  ) {
    showError(
      'Nieprawidłowy zakres lat',
      'Rok początkowy nie może być późniejszy niż rok końcowy.',
    );
    return;
  }

  const city = findCity(input);
  const citySlug = city ? city.slug : normalizeCityName(input)
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '');
  const cityDisplay = city ? city.display : input;

  state.currentCity = citySlug;
  document.getElementById('cityInput').value = cityDisplay;
  showLoading(cityDisplay);

  try {
    const market = state.filters.market || 'secondary';
    const priceType = state.filters.price_type || 'transaction';
    const [priceData, summary] = await Promise.all([
      Api.getPrices(citySlug, {
        market: state.filters.market || undefined,
        price_type: state.filters.price_type || undefined,
        year_from: state.filters.year_from || undefined,
        year_to: state.filters.year_to || undefined,
      }),
      Api.getSummary(citySlug, market, priceType),
    ]);

    if (requestId !== state.searchRequestId) return;
    renderResults(priceData.records, summary, cityDisplay);
    showToast(`Wczytano ${formatRecordCount(priceData.records.length)}.`, 'success');
  } catch (error) {
    if (requestId !== state.searchRequestId) return;
    console.error('Nie udało się pobrać cen:', error);
    if (error instanceof NotFoundError) {
      showError('Brak danych', 'Nie znaleziono danych dla wybranego miasta i filtrów.');
    } else {
      showError(
        'Nie udało się pobrać danych',
        'Sprawdź połączenie z serwerem i spróbuj ponownie.',
      );
    }
  }
}

function renderResults(records, summary, cityDisplay) {
  showState('results');
  document.getElementById('searchBtn').disabled = false;

  const city = summary?.city_display || cityDisplay;
  document.getElementById('resultsCityLabel').textContent =
    `📍 ${city} — ${formatRecordCount(records.length)}`;

  renderStats(summary);
  renderChart(records, city);
  renderTable(records);

  window.setTimeout(() => {
    ['statsGrid', 'chartSection', 'tableSection', 'compareSection']
      .forEach((id) => document.getElementById(id).classList.add('visible'));
  }, 50);
}

function formatRecordCount(count) {
  const plural = new Intl.PluralRules('pl').select(count);
  const phrase = {
    one: 'rekord kwartalny',
    few: 'rekordy kwartalne',
    many: 'rekordów kwartalnych',
    other: 'rekordu kwartalnego',
  }[plural];
  return `${count} ${phrase}`;
}

function marketLabel(market) {
  if (market === 'primary') return 'rynek pierwotny';
  if (market === 'secondary') return 'rynek wtórny';
  return 'rynek pierwotny i wtórny';
}

function priceTypeLabel(priceType) {
  if (priceType === 'offer') return 'cena ofertowa';
  if (priceType === 'transaction') return 'cena transakcyjna';
  return 'ceny ofertowe i transakcyjne';
}

function formatQuarter(year, quarter) {
  const quarterNames = ['I', 'II', 'III', 'IV'];
  return `${quarterNames[quarter - 1]} kw. ${year}`;
}

function renderStats(summary) {
  const statIds = ['statLatest', 'statYoy', 'statMin', 'statMax'];
  if (!summary || summary.latest_price == null) {
    statIds.forEach((id) => {
      document.getElementById(id).textContent = '–';
    });
    document.getElementById('statLatestPeriod').textContent = '';
    document.getElementById('statYoyBadge').textContent = '';
    return;
  }

  document.getElementById('statLatest').textContent =
    `${formatPLN(summary.latest_price)} PLN`;
  document.getElementById('statLatestPeriod').textContent =
    `${formatQuarter(summary.latest_year, summary.latest_quarter)} · ` +
    `${marketLabel(summary.market)} · ${priceTypeLabel(summary.price_type)}`;

  const change = summary.price_change_yoy;
  document.getElementById('statYoy').textContent =
    change == null ? '–' : `${change > 0 ? '+' : ''}${change}%`;

  const badge = document.getElementById('statYoyBadge');
  if (change == null) {
    badge.textContent = '';
  } else {
    const direction = change > 0 ? 'up' : change < 0 ? 'down' : 'flat';
    const icon = change > 0 ? '▲' : change < 0 ? '▼' : '→';
    const label = change > 0 ? 'wzrost r/r' : change < 0 ? 'spadek r/r' : 'bez zmian r/r';
    badge.innerHTML = `<span class="stat-badge ${direction}">${icon} ${label}</span>`;
  }

  document.getElementById('statMin').textContent =
    `${formatPLN(summary.min_price)} PLN`;
  document.getElementById('statMax').textContent =
    `${formatPLN(summary.max_price)} PLN`;
}

function renderChart(records, cityDisplay) {
  document.getElementById('chartTitle').textContent = `Ceny mieszkań — ${cityDisplay}`;
  document.getElementById('chartSubtitle').textContent =
    `${marketDescription(records)} · ${priceTypeDescription(records)} · PLN/m²`;
  Charts.render(records, state.chartType);
}

function marketDescription(records) {
  const markets = new Set(records.map((record) => record.market));
  if (markets.size > 1) return 'rynek pierwotny i wtórny';
  return marketLabel(records[0]?.market);
}

function priceTypeDescription(records) {
  const priceTypes = new Set(records.map((record) => record.price_type));
  if (priceTypes.size > 1) return 'ceny ofertowe i transakcyjne';
  return priceTypeLabel(records[0]?.price_type);
}

function renderTable(records) {
  const rowsBySeries = new Map();
  const rows = records.map((record) => {
    const series = `${record.market}:${record.price_type}`;
    const period = record.year * 4 + record.quarter;
    const previous = rowsBySeries.get(series);
    const change = previous?.period === period - 1 && previous.price > 0
      ? ((record.price_per_sqm - previous.price) / previous.price) * 100
      : null;

    rowsBySeries.set(series, { period, price: record.price_per_sqm });
    return { ...record, change };
  });

  const body = document.getElementById('tableBody');
  document.getElementById('tableSubtitle').textContent =
    `${formatRecordCount(records.length)} · PLN/m²`;

  if (!rows.length) {
    body.innerHTML = '<tr><td colspan="7" class="empty-table">Brak danych dla wybranych filtrów.</td></tr>';
    return;
  }

  body.innerHTML = rows.reverse().map((record) => {
    const averageNegotiation =
      record.average_negotiation_pct == null
        ? '<span class="text-muted">–</span>'
        : `${record.average_negotiation_pct > 0 ? '+' : ''}` +
          `${record.average_negotiation_pct.toFixed(2)}%`;
    const change = record.change == null
      ? '<span class="text-muted">–</span>'
      : `<span class="${record.change >= 0 ? 'text-success' : 'text-danger'}">` +
        `${record.change >= 0 ? '▲' : '▼'} ${Math.abs(record.change).toFixed(1)}%</span>`;

    return `
      <tr>
        <td>${record.year}</td>
        <td>${formatQuarter(record.year, record.quarter).replace(` ${record.year}`, '')}</td>
        <td><span class="badge-market ${record.market}">${marketLabel(record.market)}</span></td>
        <td><span class="badge-market badge-type ${record.price_type}">${priceTypeLabel(record.price_type)}</span></td>
        <td class="mono">${formatPLN(record.price_per_sqm)}</td>
        <td>${averageNegotiation}</td>
        <td>${change}</td>
      </tr>
    `;
  }).join('');
}

async function doCompare() {
  const cityA = document.getElementById('compareCity1').value;
  const cityB = document.getElementById('compareCity2').value;
  const result = document.getElementById('compareResult');

  if (!cityA || !cityB) {
    showToast('Wybierz dwa miasta do porównania.', 'error');
    return;
  }
  if (cityA === cityB) {
    showToast('Wybierz dwa różne miasta.', 'error');
    return;
  }

  result.innerHTML = '<div class="spinner" role="status" aria-label="Porównywanie miast"></div>';
  result.style.display = 'block';

  try {
    const data = await Api.compare(
      cityA,
      cityB,
      state.filters.market || 'secondary',
      state.filters.price_type || 'transaction',
    );
    result.innerHTML = renderComparison(data);
  } catch (error) {
    console.error('Nie udało się porównać miast:', error);
    result.textContent = 'Nie udało się porównać cen. Spróbuj ponownie.';
  }
}

function renderComparison(data) {
  const difference = data.difference_pln;
  const differenceClass = difference > 0 ? 'pos' : difference < 0 ? 'neg' : '';
  const differenceIcon = difference > 0 ? '▲' : difference < 0 ? '▼' : '';

  return `
    <div class="compare-result">
      ${renderComparisonCard(data.city_a)}
      <div class="compare-diff">
        <div class="compare-diff-icon">⇄</div>
        <div class="compare-diff-value ${differenceClass}">
          ${difference == null ? '–' : `${differenceIcon} ${formatPLN(Math.abs(difference))} PLN`}
        </div>
        <div class="compare-diff-caption">
          ${data.difference_pct == null ? '' : `${Math.abs(data.difference_pct).toFixed(1)}%`}
        </div>
      </div>
      ${renderComparisonCard(data.city_b)}
    </div>
  `;
}

function renderComparisonCard(summary) {
  const change = summary.price_change_yoy;
  const changeBadge = change == null ? '' : `
    <div class="stat-badge ${change >= 0 ? 'up' : 'down'} compare-change">
      ${change >= 0 ? '▲' : '▼'} ${Math.abs(change)}% r/r
    </div>
  `;

  return `
    <div class="compare-city-card">
      <div class="compare-city-name">${summary.city_display}</div>
      <div class="compare-city-price">
        ${formatPLN(summary.latest_price)}
        <span class="compare-price-unit">PLN/m²</span>
      </div>
      <div class="compare-city-sub">
        ${formatQuarter(summary.latest_year, summary.latest_quarter)}
      </div>
      ${changeBadge}
    </div>
  `;
}

function switchChartType(type, button) {
  state.chartType = type;
  document.querySelectorAll('.chart-tab')
    .forEach((tab) => tab.classList.remove('active'));
  button.classList.add('active');
  Charts.switchType(type);
}

function showState(name) {
  const states = {
    initial: 'initialState',
    loading: 'loadingState',
    error: 'errorState',
    results: 'resultsState',
  };
  Object.values(states).forEach((id) => {
    document.getElementById(id).style.display = 'none';
  });
  document.getElementById(states[name]).style.display = 'block';
}

function showLoading(city) {
  showState('loading');
  document.getElementById('loadingCity').textContent =
    `Pobieranie danych dla miasta: ${city}`;
  document.getElementById('searchBtn').disabled = true;
}

function showError(title, message) {
  showState('error');
  document.getElementById('errorTitle').textContent = title;
  document.getElementById('errorMsg').textContent = message;
  document.getElementById('searchBtn').disabled = false;
}

function showToast(message, type = 'info') {
  const toast = document.getElementById('toast');
  const icons = { success: '✓', error: '✕', info: 'ℹ' };
  const icon = document.createElement('span');
  icon.textContent = icons[type] || icons.info;
  toast.className = `${type} show`;
  toast.replaceChildren(icon, document.createTextNode(` ${message}`));

  window.clearTimeout(showToast.timeoutId);
  showToast.timeoutId = window.setTimeout(
    () => toast.classList.remove('show'),
    3500,
  );
}
