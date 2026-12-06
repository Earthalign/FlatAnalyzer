// ====================================================
// Embedded demonstration data; this version does not fetch live updates.
// ====================================================
const STATIC_CITIES = [
  { slug: 'warszawa', display: 'Warszawa' }, { slug: 'krakow', display: 'Kraków' },
  { slug: 'wroclaw', display: 'Wrocław' }, { slug: 'gdansk', display: 'Gdańsk' },
  { slug: 'poznan', display: 'Poznań' }, { slug: 'lodz', display: 'Łódź' },
  { slug: 'katowice', display: 'Katowice' }, { slug: 'lublin', display: 'Lublin' },
  { slug: 'szczecin', display: 'Szczecin' }, { slug: 'bialystok', display: 'Białystok' },
  { slug: 'rzeszow', display: 'Rzeszów' }, { slug: 'bydgoszcz', display: 'Bydgoszcz' },
  { slug: 'gdynia', display: 'Gdynia' }, { slug: 'olsztyn', display: 'Olsztyn' },
  { slug: 'oborniki-slaskie', display: 'Oborniki Śląskie' }
];

// Compact dataset: [city, city_display, year, quarter, market, price_type, price_per_sqm]
const RAW = [
  ['warszawa', 'Warszawa', 2015, 1, 'secondary', 'transaction', 7200], ['warszawa', 'Warszawa', 2016, 1, 'secondary', 'transaction', 7450],
  ['warszawa', 'Warszawa', 2017, 1, 'secondary', 'transaction', 7620], ['warszawa', 'Warszawa', 2018, 1, 'secondary', 'transaction', 8050],
  ['warszawa', 'Warszawa', 2018, 2, 'secondary', 'transaction', 8300], ['warszawa', 'Warszawa', 2018, 3, 'secondary', 'transaction', 8550],
  ['warszawa', 'Warszawa', 2018, 4, 'secondary', 'transaction', 8700], ['warszawa', 'Warszawa', 2019, 1, 'secondary', 'transaction', 8900],
  ['warszawa', 'Warszawa', 2019, 2, 'secondary', 'transaction', 9050], ['warszawa', 'Warszawa', 2019, 3, 'secondary', 'transaction', 9200],
  ['warszawa', 'Warszawa', 2019, 4, 'secondary', 'transaction', 9380], ['warszawa', 'Warszawa', 2020, 1, 'secondary', 'transaction', 9500],
  ['warszawa', 'Warszawa', 2020, 2, 'secondary', 'transaction', 9450], ['warszawa', 'Warszawa', 2020, 3, 'secondary', 'transaction', 9600],
  ['warszawa', 'Warszawa', 2020, 4, 'secondary', 'transaction', 9850], ['warszawa', 'Warszawa', 2021, 1, 'secondary', 'transaction', 10200],
  ['warszawa', 'Warszawa', 2021, 2, 'secondary', 'transaction', 10600], ['warszawa', 'Warszawa', 2021, 3, 'secondary', 'transaction', 11000],
  ['warszawa', 'Warszawa', 2021, 4, 'secondary', 'transaction', 11400], ['warszawa', 'Warszawa', 2022, 1, 'secondary', 'transaction', 11900],
  ['warszawa', 'Warszawa', 2022, 2, 'secondary', 'transaction', 12200], ['warszawa', 'Warszawa', 2022, 3, 'secondary', 'transaction', 12400],
  ['warszawa', 'Warszawa', 2022, 4, 'secondary', 'transaction', 12500], ['warszawa', 'Warszawa', 2023, 1, 'secondary', 'transaction', 12800],
  ['warszawa', 'Warszawa', 2023, 2, 'secondary', 'transaction', 13200], ['warszawa', 'Warszawa', 2023, 3, 'secondary', 'transaction', 13900],
  ['warszawa', 'Warszawa', 2023, 4, 'secondary', 'transaction', 14600], ['warszawa', 'Warszawa', 2024, 1, 'secondary', 'transaction', 15200],
  ['warszawa', 'Warszawa', 2024, 2, 'secondary', 'transaction', 15500], ['warszawa', 'Warszawa', 2024, 3, 'secondary', 'transaction', 15700],
  ['warszawa', 'Warszawa', 2024, 4, 'secondary', 'transaction', 15900], ['warszawa', 'Warszawa', 2025, 1, 'secondary', 'transaction', 16100],
  ['warszawa', 'Warszawa', 2015, 1, 'primary', 'transaction', 7250], ['warszawa', 'Warszawa', 2018, 1, 'primary', 'transaction', 8050],
  ['warszawa', 'Warszawa', 2020, 1, 'primary', 'transaction', 9400], ['warszawa', 'Warszawa', 2021, 1, 'primary', 'transaction', 10100],
  ['warszawa', 'Warszawa', 2022, 1, 'primary', 'transaction', 11800], ['warszawa', 'Warszawa', 2023, 1, 'primary', 'transaction', 12700],
  ['warszawa', 'Warszawa', 2024, 1, 'primary', 'transaction', 15000], ['warszawa', 'Warszawa', 2025, 1, 'primary', 'transaction', 15900],
  ['warszawa', 'Warszawa', 2015, 1, 'secondary', 'offer', 7900], ['warszawa', 'Warszawa', 2018, 1, 'secondary', 'offer', 8800],
  ['warszawa', 'Warszawa', 2020, 1, 'secondary', 'offer', 10350], ['warszawa', 'Warszawa', 2021, 1, 'secondary', 'offer', 11100],
  ['warszawa', 'Warszawa', 2022, 1, 'secondary', 'offer', 12900], ['warszawa', 'Warszawa', 2023, 1, 'secondary', 'offer', 13800],
  ['warszawa', 'Warszawa', 2024, 1, 'secondary', 'offer', 16200], ['warszawa', 'Warszawa', 2025, 1, 'secondary', 'offer', 17100],

  ['krakow', 'Krakow', 2015, 1, 'secondary', 'transaction', 6500], ['krakow', 'Krakow', 2016, 1, 'secondary', 'transaction', 6680],
  ['krakow', 'Krakow', 2017, 1, 'secondary', 'transaction', 6900], ['krakow', 'Krakow', 2018, 1, 'secondary', 'transaction', 7450],
  ['krakow', 'Krakow', 2019, 1, 'secondary', 'transaction', 7950], ['krakow', 'Krakow', 2020, 1, 'secondary', 'transaction', 8350],
  ['krakow', 'Krakow', 2021, 1, 'secondary', 'transaction', 9050], ['krakow', 'Krakow', 2022, 1, 'secondary', 'transaction', 10200],
  ['krakow', 'Krakow', 2023, 1, 'secondary', 'transaction', 11900], ['krakow', 'Krakow', 2024, 1, 'secondary', 'transaction', 13900],
  ['krakow', 'Krakow', 2025, 1, 'secondary', 'transaction', 14800],
  ['krakow', 'Krakow', 2015, 1, 'primary', 'transaction', 6400], ['krakow', 'Krakow', 2018, 1, 'primary', 'transaction', 7350],
  ['krakow', 'Krakow', 2021, 1, 'primary', 'transaction', 8950], ['krakow', 'Krakow', 2023, 1, 'primary', 'transaction', 11800],
  ['krakow', 'Krakow', 2024, 1, 'primary', 'transaction', 13700], ['krakow', 'Krakow', 2025, 1, 'primary', 'transaction', 14600],
  ['krakow', 'Krakow', 2015, 1, 'secondary', 'offer', 7200], ['krakow', 'Krakow', 2018, 1, 'secondary', 'offer', 8200],
  ['krakow', 'Krakow', 2021, 1, 'secondary', 'offer', 9800], ['krakow', 'Krakow', 2023, 1, 'secondary', 'offer', 12800],
  ['krakow', 'Krakow', 2024, 1, 'secondary', 'offer', 14900], ['krakow', 'Krakow', 2025, 1, 'secondary', 'offer', 15700],

  ['wroclaw', 'Wroclaw', 2015, 1, 'secondary', 'transaction', 5650], ['wroclaw', 'Wroclaw', 2018, 1, 'secondary', 'transaction', 6900],
  ['wroclaw', 'Wroclaw', 2020, 1, 'secondary', 'transaction', 7700], ['wroclaw', 'Wroclaw', 2021, 1, 'secondary', 'transaction', 8600],
  ['wroclaw', 'Wroclaw', 2022, 1, 'secondary', 'transaction', 9800], ['wroclaw', 'Wroclaw', 2023, 1, 'secondary', 'transaction', 11300],
  ['wroclaw', 'Wroclaw', 2024, 1, 'secondary', 'transaction', 12900], ['wroclaw', 'Wroclaw', 2025, 1, 'secondary', 'transaction', 13600],
  ['wroclaw', 'Wroclaw', 2015, 1, 'primary', 'transaction', 5600], ['wroclaw', 'Wroclaw', 2018, 1, 'primary', 'transaction', 6800],
  ['wroclaw', 'Wroclaw', 2021, 1, 'primary', 'transaction', 8500], ['wroclaw', 'Wroclaw', 2023, 1, 'primary', 'transaction', 11200],
  ['wroclaw', 'Wroclaw', 2024, 1, 'primary', 'transaction', 12700], ['wroclaw', 'Wroclaw', 2025, 1, 'primary', 'transaction', 13400],

  ['gdansk', 'Gdansk', 2015, 1, 'secondary', 'transaction', 5550], ['gdansk', 'Gdansk', 2018, 1, 'secondary', 'transaction', 7000],
  ['gdansk', 'Gdansk', 2020, 1, 'secondary', 'transaction', 8300], ['gdansk', 'Gdansk', 2021, 1, 'secondary', 'transaction', 9300],
  ['gdansk', 'Gdansk', 2022, 1, 'secondary', 'transaction', 10600], ['gdansk', 'Gdansk', 2023, 1, 'secondary', 'transaction', 12100],
  ['gdansk', 'Gdansk', 2024, 1, 'secondary', 'transaction', 13800], ['gdansk', 'Gdansk', 2025, 1, 'secondary', 'transaction', 14500],
  ['gdansk', 'Gdansk', 2015, 1, 'primary', 'transaction', 5500], ['gdansk', 'Gdansk', 2018, 1, 'primary', 'transaction', 6900],
  ['gdansk', 'Gdansk', 2021, 1, 'primary', 'transaction', 9200], ['gdansk', 'Gdansk', 2023, 1, 'primary', 'transaction', 12000],
  ['gdansk', 'Gdansk', 2024, 1, 'primary', 'transaction', 13600], ['gdansk', 'Gdansk', 2025, 1, 'primary', 'transaction', 14300],

  ['poznan', 'Poznan', 2015, 1, 'secondary', 'transaction', 5400], ['poznan', 'Poznan', 2018, 1, 'secondary', 'transaction', 6400],
  ['poznan', 'Poznan', 2021, 1, 'secondary', 'transaction', 8300], ['poznan', 'Poznan', 2022, 1, 'secondary', 'transaction', 9300],
  ['poznan', 'Poznan', 2023, 1, 'secondary', 'transaction', 10600], ['poznan', 'Poznan', 2024, 1, 'secondary', 'transaction', 11900],
  ['poznan', 'Poznan', 2025, 1, 'secondary', 'transaction', 12500],
  ['poznan', 'Poznan', 2021, 1, 'primary', 'transaction', 8200], ['poznan', 'Poznan', 2023, 1, 'primary', 'transaction', 10500],
  ['poznan', 'Poznan', 2024, 1, 'primary', 'transaction', 11700], ['poznan', 'Poznan', 2025, 1, 'primary', 'transaction', 12300],

  ['lodz', 'Lodz', 2015, 1, 'secondary', 'transaction', 3300], ['lodz', 'Lodz', 2018, 1, 'secondary', 'transaction', 3900],
  ['lodz', 'Lodz', 2021, 1, 'secondary', 'transaction', 5500], ['lodz', 'Lodz', 2022, 1, 'secondary', 'transaction', 6500],
  ['lodz', 'Lodz', 2023, 1, 'secondary', 'transaction', 7600], ['lodz', 'Lodz', 2024, 1, 'secondary', 'transaction', 8400],
  ['lodz', 'Lodz', 2025, 1, 'secondary', 'transaction', 8800],
  ['lodz', 'Lodz', 2021, 1, 'primary', 'transaction', 6500], ['lodz', 'Lodz', 2023, 1, 'primary', 'transaction', 9100],
  ['lodz', 'Lodz', 2024, 1, 'primary', 'transaction', 9900], ['lodz', 'Lodz', 2025, 1, 'primary', 'transaction', 10400],

  ['katowice', 'Katowice', 2015, 1, 'secondary', 'transaction', 3500], ['katowice', 'Katowice', 2018, 1, 'secondary', 'transaction', 4300],
  ['katowice', 'Katowice', 2021, 1, 'secondary', 'transaction', 5700], ['katowice', 'Katowice', 2022, 1, 'secondary', 'transaction', 6600],
  ['katowice', 'Katowice', 2023, 1, 'secondary', 'transaction', 7800], ['katowice', 'Katowice', 2024, 1, 'secondary', 'transaction', 9000],
  ['katowice', 'Katowice', 2025, 1, 'secondary', 'transaction', 9500],
  ['katowice', 'Katowice', 2021, 1, 'primary', 'transaction', 7200], ['katowice', 'Katowice', 2023, 1, 'primary', 'transaction', 9600],
  ['katowice', 'Katowice', 2024, 1, 'primary', 'transaction', 10900], ['katowice', 'Katowice', 2025, 1, 'primary', 'transaction', 11500],

  ['lublin', 'Lublin', 2015, 1, 'secondary', 'transaction', 3900], ['lublin', 'Lublin', 2020, 1, 'secondary', 'transaction', 5200],
  ['lublin', 'Lublin', 2022, 1, 'secondary', 'transaction', 6700], ['lublin', 'Lublin', 2024, 1, 'secondary', 'transaction', 8900],
  ['lublin', 'Lublin', 2025, 1, 'secondary', 'transaction', 9400],
  ['lublin', 'Lublin', 2020, 1, 'primary', 'transaction', 6100], ['lublin', 'Lublin', 2022, 1, 'primary', 'transaction', 8000],
  ['lublin', 'Lublin', 2024, 1, 'primary', 'transaction', 10500], ['lublin', 'Lublin', 2025, 1, 'primary', 'transaction', 11000],

  ['szczecin', 'Szczecin', 2015, 1, 'secondary', 'transaction', 3400], ['szczecin', 'Szczecin', 2020, 1, 'secondary', 'transaction', 4800],
  ['szczecin', 'Szczecin', 2022, 1, 'secondary', 'transaction', 6400], ['szczecin', 'Szczecin', 2024, 1, 'secondary', 'transaction', 8500],
  ['szczecin', 'Szczecin', 2025, 1, 'secondary', 'transaction', 8900],
  ['szczecin', 'Szczecin', 2020, 1, 'primary', 'transaction', 5900], ['szczecin', 'Szczecin', 2022, 1, 'primary', 'transaction', 7800],
  ['szczecin', 'Szczecin', 2024, 1, 'primary', 'transaction', 10200], ['szczecin', 'Szczecin', 2025, 1, 'primary', 'transaction', 10700],

  ['bialystok', 'Bialystok', 2015, 1, 'secondary', 'transaction', 3300], ['bialystok', 'Bialystok', 2020, 1, 'secondary', 'transaction', 4500],
  ['bialystok', 'Bialystok', 2022, 1, 'secondary', 'transaction', 6100], ['bialystok', 'Bialystok', 2024, 1, 'secondary', 'transaction', 8000],
  ['bialystok', 'Bialystok', 2025, 1, 'secondary', 'transaction', 8400],
  ['bialystok', 'Bialystok', 2020, 1, 'primary', 'transaction', 5650], ['bialystok', 'Bialystok', 2022, 1, 'primary', 'transaction', 7600],
  ['bialystok', 'Bialystok', 2024, 1, 'primary', 'transaction', 9900], ['bialystok', 'Bialystok', 2025, 1, 'primary', 'transaction', 10400],

  ['rzeszow', 'Rzeszow', 2015, 1, 'secondary', 'transaction', 3800], ['rzeszow', 'Rzeszow', 2020, 1, 'secondary', 'transaction', 4900],
  ['rzeszow', 'Rzeszow', 2022, 1, 'secondary', 'transaction', 6500], ['rzeszow', 'Rzeszow', 2024, 1, 'secondary', 'transaction', 8400],
  ['rzeszow', 'Rzeszow', 2025, 1, 'secondary', 'transaction', 8800],
  ['rzeszow', 'Rzeszow', 2020, 1, 'primary', 'transaction', 5800], ['rzeszow', 'Rzeszow', 2022, 1, 'primary', 'transaction', 7700],
  ['rzeszow', 'Rzeszow', 2024, 1, 'primary', 'transaction', 10000], ['rzeszow', 'Rzeszow', 2025, 1, 'primary', 'transaction', 10500],

  ['bydgoszcz', 'Bydgoszcz', 2015, 1, 'secondary', 'transaction', 3300], ['bydgoszcz', 'Bydgoszcz', 2020, 1, 'secondary', 'transaction', 4400],
  ['bydgoszcz', 'Bydgoszcz', 2022, 1, 'secondary', 'transaction', 5900], ['bydgoszcz', 'Bydgoszcz', 2024, 1, 'secondary', 'transaction', 7600],
  ['bydgoszcz', 'Bydgoszcz', 2025, 1, 'secondary', 'transaction', 8000],
  ['bydgoszcz', 'Bydgoszcz', 2020, 1, 'primary', 'transaction', 5650], ['bydgoszcz', 'Bydgoszcz', 2022, 1, 'primary', 'transaction', 7400],
  ['bydgoszcz', 'Bydgoszcz', 2024, 1, 'primary', 'transaction', 9400], ['bydgoszcz', 'Bydgoszcz', 2025, 1, 'primary', 'transaction', 9900],

  ['gdynia', 'Gdynia', 2015, 1, 'secondary', 'transaction', 5600], ['gdynia', 'Gdynia', 2020, 1, 'secondary', 'transaction', 7700],
  ['gdynia', 'Gdynia', 2022, 1, 'secondary', 'transaction', 9800], ['gdynia', 'Gdynia', 2024, 1, 'secondary', 'transaction', 12200],
  ['gdynia', 'Gdynia', 2025, 1, 'secondary', 'transaction', 12800],
  ['gdynia', 'Gdynia', 2020, 1, 'primary', 'transaction', 7900], ['gdynia', 'Gdynia', 2022, 1, 'primary', 'transaction', 10100],
  ['gdynia', 'Gdynia', 2024, 1, 'primary', 'transaction', 12800], ['gdynia', 'Gdynia', 2025, 1, 'primary', 'transaction', 13400],

  ['olsztyn', 'Olsztyn', 2015, 1, 'primary', 'transaction', 3950], ['olsztyn', 'Olsztyn', 2020, 1, 'primary', 'transaction', 5550],
  ['olsztyn', 'Olsztyn', 2022, 1, 'primary', 'transaction', 7300], ['olsztyn', 'Olsztyn', 2024, 1, 'primary', 'transaction', 9500],
  ['olsztyn', 'Olsztyn', 2025, 1, 'primary', 'transaction', 10000],

  ['oborniki-slaskie', 'Oborniki Slaskie', 2024, 1, 'secondary', 'offer', 9800],
  ['oborniki-slaskie', 'Oborniki Slaskie', 2024, 2, 'secondary', 'offer', 9950],
  ['oborniki-slaskie', 'Oborniki Slaskie', 2024, 3, 'secondary', 'offer', 10050],
  ['oborniki-slaskie', 'Oborniki Slaskie', 2024, 4, 'secondary', 'offer', 10120],
  ['oborniki-slaskie', 'Oborniki Slaskie', 2025, 1, 'secondary', 'offer', 10170.0],

  ['oborniki-slaskie', 'Oborniki Slaskie', 2024, 4, 'secondary', 'transaction', 9700],
  ['oborniki-slaskie', 'Oborniki Slaskie', 2025, 1, 'secondary', 'transaction', 9850],

  ['oborniki-slaskie', 'Oborniki Slaskie', 2024, 4, 'primary', 'transaction', 10500],
  ['oborniki-slaskie', 'Oborniki Slaskie', 2025, 1, 'primary', 'transaction', 10800]
];

function getAverageNegotiationPercentages(records) {
  const pricesByPeriod = new Map();

  for (const record of records) {
    const periodKey = `${record[4]}:${record[2]}:${record[3]}`;
    const prices = pricesByPeriod.get(periodKey) || {};
    prices[record[5]] = record[6];
    pricesByPeriod.set(periodKey, prices);
  }

  return new Map(
    [...pricesByPeriod].flatMap(([periodKey, prices]) => {
      if (prices.offer == null || prices.transaction == null) return [];
      const percentage =
        (prices.transaction - prices.offer) / prices.offer * 100;
      return [[periodKey, Math.round(percentage * 100) / 100]];
    }),
  );
}

// ====================================================
// STATIC API (mirrors FastAPI responses)
// ====================================================
const StaticApi = {
  getCities() { return STATIC_CITIES; },
  getPrices(city, opts = {}) {
    const cityRecords = RAW.filter(r => r[0] === city);
    const percentages = getAverageNegotiationPercentages(cityRecords);
    let recs = cityRecords;
    if (opts.market) recs = recs.filter(r => r[4] === opts.market);
    if (opts.price_type) recs = recs.filter(r => r[5] === opts.price_type);
    if (opts.year_from) recs = recs.filter(r => r[2] >= +opts.year_from);
    if (opts.year_to) recs = recs.filter(r => r[2] <= +opts.year_to);
    const records = recs.sort((a, b) => a[2] - b[2] || a[3] - b[3]).map(r => ({
      city: r[0], city_display: r[1], year: r[2], quarter: r[3], market: r[4], price_type: r[5], price_per_sqm: r[6],
      average_negotiation_pct: r[5] === 'transaction'
        ? percentages.get(`${r[4]}:${r[2]}:${r[3]}`) ?? null
        : null,
    }));
    if (!records.length) {
      const error = new Error('Nie znaleziono danych dla wybranego miasta i filtrów.');
      error.name = 'NotFoundError';
      throw error;
    }
    return { records };
  },
  getSummary(city, market = 'secondary', priceType = 'transaction') {
    const recs = RAW.filter(
      r => r[0] === city && r[4] === market && r[5] === priceType
    );

    if (!recs.length) return null;
    recs.sort((a, b) => a[2] - b[2] || a[3] - b[3]);
    const prices = recs.map(r => r[6]);
    const latest = recs[recs.length - 1];
    const previousYearRecord = recs.find(
      r => r[2] === latest[2] - 1 && r[3] === latest[3]
    );
    const yoy = previousYearRecord
      ? Math.round((latest[6] - previousYearRecord[6]) / previousYearRecord[6] * 10000) / 100
      : null;
    const cityDisplay = STATIC_CITIES.find(item => item.slug === city)?.display || latest[1];
    return {
      city, city_display: cityDisplay, market, price_type: priceType,
      latest_price: latest[6], latest_year: latest[2], latest_quarter: latest[3],
      min_price: Math.min(...prices), max_price: Math.max(...prices),
      price_change_yoy: yoy, records_count: recs.length,
      available_years: [...new Set(recs.map(r => r[2]))].sort()
    };
  }
};

// ====================================================
// CHART.JS
// ====================================================
const CHART_COLORS = {
  primary: 'rgba(99,102,241,1)', primaryFill: 'rgba(99,102,241,0.12)',
  secondary: 'rgba(34,211,238,1)', secondaryFill: 'rgba(34,211,238,0.08)',
  offer: 'rgba(245,158,11,1)', offerFill: 'rgba(245,158,11,0.08)',
  transaction: 'rgba(16,185,129,1)', transactionFill: 'rgba(16,185,129,0.08)',
};
let _chart = null, _chartType = 'line';
const chartOpts = {
  responsive: true, maintainAspectRatio: false,
  interaction: { mode: 'index', intersect: false },
  plugins: {
    legend: { display: false }, tooltip: {
      backgroundColor: 'rgba(17,24,39,0.95)', borderColor: 'rgba(99,102,241,0.3)', borderWidth: 1,
      titleColor: '#f1f5f9', bodyColor: '#94a3b8', padding: 12, cornerRadius: 8,
      callbacks: { label: ctx => `  ${ctx.dataset.label}: ${fmtPLN(ctx.parsed.y)} PLN/m²` }
    }
  },
  scales: {
    x: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#4b5563', font: { size: 11, family: 'Inter' } } },
    y: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#4b5563', font: { size: 11, family: 'JetBrains Mono' }, callback: v => fmtPLN(v) } }
  },
  elements: { point: { radius: 3, hoverRadius: 6, borderWidth: 2 }, line: { tension: 0.35, borderWidth: 2.5 } }
};
function buildChart(records, type) {
  const groups = {};
  records.forEach(r => {
    const k = `${r.market}__${r.price_type}`;
    if (!groups[k]) groups[k] = { market: r.market, type: r.price_type, pts: {} };
    groups[k].pts[`${r.year} Q${r.quarter}`] = r.price_per_sqm;
  });
  const allP = [...new Set(records.map(r => `${r.year} Q${r.quarter}`))].sort((a, b) => {
    const [ya, qa] = a.split(' Q').map(Number); const [yb, qb] = b.split(' Q').map(Number);
    return ya !== yb ? ya - yb : qa - qb;
  });
  const datasets = Object.values(groups).map(g => {
    const ck = g.type === 'offer' ? 'offer' : g.market === 'primary' ? 'primary' : 'secondary';
    return {
      label: `${g.market === 'primary' ? 'Rynek pierwotny' : 'Rynek wtórny'} · ${g.type === 'offer' ? 'cena ofertowa' : 'cena transakcyjna'}`,
      data: allP.map(p => g.pts[p] ?? null),
      borderColor: CHART_COLORS[ck], backgroundColor: CHART_COLORS[ck + 'Fill'],
      fill: type === 'line', spanGaps: true, borderRadius: 4
    };
  });
  return { labels: allP, datasets };
}
function renderChart(records, city) {
  if (_chart) { _chart.destroy(); _chart = null; }
  const { labels, datasets } = buildChart(records, _chartType);

  // Safe check for empty or single-point datasets for bar/line charts
  const hasData = datasets.some(ds => ds.data.some(v => v !== null));
  if (!hasData) {
    document.getElementById('priceChart').style.display = 'none';
    return;
  }
  document.getElementById('priceChart').style.display = 'block';

  const ctx = document.getElementById('priceChart').getContext('2d');
  _chart = new Chart(ctx, { type: _chartType, data: { labels, datasets }, options: chartOpts });
  document.getElementById('chartLegend').innerHTML = datasets.map(ds =>
    `<div class="legend-item"><div class="legend-dot" style="background:${ds.borderColor}"></div>${ds.label}</div>`
  ).join('');
}
function switchChartType(type, btn) {
  _chartType = type;
  document.querySelectorAll('.chart-tab').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  if (currentRecords.length) renderChart(currentRecords, currentCity);
}

// ====================================================
// APP STATE
// ====================================================
const state = { market: 'secondary', price_type: '', year_from: '', year_to: '' };
let currentCity = null, currentRecords = [], currentSummary = null;
let searchRequestId = 0;

document.addEventListener('DOMContentLoaded', () => {
  populateYears();
  renderCityGrid();
  setupInput();
});

function goHome() {
  currentCity = null;
  currentRecords = [];
  currentSummary = null;
  document.getElementById('cityInput').value = '';
  setState('initial');
  // Reset filters
  state.market = 'secondary';
  state.price_type = '';
  document.querySelectorAll('.filter-btn').forEach(btn => {
    btn.classList.remove('active');
    if (btn.dataset.filter === 'market' && btn.dataset.value === 'secondary') btn.classList.add('active');
    if (btn.dataset.filter === 'price_type' && btn.dataset.value === '') btn.classList.add('active');
  });
}

function populateYears() {
  const opts = `<option value="">Wszystkie lata</option>` +
    Array.from({ length: 11 }, (_, i) => 2015 + i).map(y => `<option value="${y}">${y}</option>`).join('');
  document.getElementById('yearFrom').innerHTML = opts;
  document.getElementById('yearTo').innerHTML = opts;
  document.getElementById('yearFrom').addEventListener('change', e => { state.year_from = e.target.value; if (currentCity) doSearch(); });
  document.getElementById('yearTo').addEventListener('change', e => { state.year_to = e.target.value; if (currentCity) doSearch(); });
}
function renderCityGrid() {
  document.getElementById('cityGrid').innerHTML =
    STATIC_CITIES.map(c => `<button class="city-pill" onclick="quickSearch('${c.slug}','${c.display}')"><i class="fas fa-city" style="font-size:0.7rem;opacity:0.5"></i>${c.display}</button>`).join('');
}
function setupInput() {
  const inp = document.getElementById('cityInput');
  const list = document.getElementById('autocompleteList');
  inp.addEventListener('input', () => {
    const q = normalizeCityName(inp.value);
    if (!q) { list.classList.remove('open'); return; }
    const m = STATIC_CITIES.filter(c =>
      normalizeCityName(c.display).includes(q) || normalizeCityName(c.slug).includes(q)
    );
    if (!m.length) { list.classList.remove('open'); return; }
    list.innerHTML = m.slice(0, 7).map(c => `<div class="autocomplete-item" onclick="quickSearch('${c.slug}','${c.display}')"><i class="fas fa-map-marker-alt" style="color:var(--accent-light);font-size:0.75rem"></i>${c.display}</div>`).join('');
    list.classList.add('open');
  });
  inp.addEventListener('keydown', e => { if (e.key === 'Enter') { list.classList.remove('open'); doSearch(); } if (e.key === 'Escape') list.classList.remove('open'); });
  document.addEventListener('click', e => { if (!e.target.closest('.search-input-wrap')) list.classList.remove('open'); });
}
function quickSearch(slug, display) {
  document.getElementById('cityInput').value = display;
  document.getElementById('autocompleteList').classList.remove('open');
  currentCity = slug; doSearch();
}
function normalizeCityName(value) {
  return value.trim().toLocaleLowerCase('pl-PL')
    .replace(/ł/g, 'l').normalize('NFD').replace(/[\u0300-\u036f]/g, '');
}
function setFilter(name, val, btn) {
  state[name] = val;
  document.querySelectorAll(`[data-filter="${name}"]`).forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  if (currentCity) doSearch();
}
function doSearch() {
  const requestId = ++searchRequestId;
  const inp = document.getElementById('cityInput').value.trim();
  if (!inp) {
    showError('Wybierz miasto', 'Wpisz nazwę miasta lub wybierz je z listy.');
    return;
  }
  if (
    state.year_from &&
    state.year_to &&
    Number(state.year_from) > Number(state.year_to)
  ) {
    showError(
      'Nieprawidłowy zakres lat',
      'Rok początkowy nie może być późniejszy niż rok końcowy.',
    );
    return;
  }

  const query = normalizeCityName(inp);
  const city = STATIC_CITIES.find(c =>
    normalizeCityName(c.display) === query || normalizeCityName(c.slug) === query
  ) || STATIC_CITIES.find(c =>
    normalizeCityName(c.display).includes(query) || normalizeCityName(c.slug).includes(query)
  );
  currentCity = city ? city.slug : query.replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const cityDisplay = city ? city.display : inp;
  document.getElementById('cityInput').value = cityDisplay;

  showLoading(cityDisplay);
  setTimeout(() => {
    if (requestId !== searchRequestId) return;
    try {
      const priceData = StaticApi.getPrices(currentCity, {
        market: state.market || undefined,
        price_type: state.price_type || undefined,
        year_from: state.year_from || undefined,
        year_to: state.year_to || undefined,
      });
      const summary = StaticApi.getSummary(
        currentCity,
        state.market || 'secondary',
        state.price_type || 'transaction',
      );
      currentRecords = priceData.records;
      currentSummary = summary;
      renderResults(priceData.records, summary, cityDisplay);
      showToast(`Wczytano ${formatRecordCount(priceData.records.length)}.`, 'success');
    } catch (error) {
      if (requestId !== searchRequestId) return;
      console.error('Nie udało się wczytać danych demonstracyjnych:', error);
      if (error.name === 'NotFoundError') {
        showError('Brak danych', error.message);
      } else {
        showError('Błąd', 'Nie udało się wczytać danych demonstracyjnych.');
      }
    }
  }, 300);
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
  return `${['I', 'II', 'III', 'IV'][quarter - 1]} kw. ${year}`;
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
function renderResults(records, summary, cityDisplay) {
  setState('results');
  const city = summary ? summary.city_display : cityDisplay;
  document.getElementById('resultsCityLabel').textContent =
    `📍 ${city} — ${formatRecordCount(records.length)}`;
  renderStats(summary);
  document.getElementById('chartTitle').textContent = `Ceny mieszkań — ${city}`;
  document.getElementById('chartSubtitle').textContent =
    `${marketDescription(records)} · ${priceTypeDescription(records)} · PLN/m²`;
  renderChart(records, city);
  renderTable(records);
  document.getElementById('tableSubtitle').textContent =
    `${formatRecordCount(records.length)} · PLN/m²`;
  setTimeout(() => {
    ['statsGrid', 'chartSection', 'tableSection'].forEach(id =>
      document.getElementById(id).classList.add('visible')
    );
  }, 50);
}
function marketDescription(records) {
  const markets = new Set(records.map(record => record.market));
  if (markets.size > 1) return 'rynek pierwotny i wtórny';
  return marketLabel(records[0]?.market);
}
function priceTypeDescription(records) {
  const priceTypes = new Set(records.map(record => record.price_type));
  if (priceTypes.size > 1) return 'ceny ofertowe i transakcyjne';
  return priceTypeLabel(records[0]?.price_type);
}
function renderStats(summary) {
  if (!summary) {
    ['statLatest', 'statYoy', 'statMin', 'statMax'].forEach(id => {
      document.getElementById(id).textContent = '–';
    });
    document.getElementById('statLatestPeriod').textContent = '';
    document.getElementById('statYoyBadge').textContent = '';
    return;
  }
  document.getElementById('statLatest').textContent = `${fmtPLN(summary.latest_price)} PLN`;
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
  document.getElementById('statMin').textContent = `${fmtPLN(summary.min_price)} PLN`;
  document.getElementById('statMax').textContent = `${fmtPLN(summary.max_price)} PLN`;
}
function renderTable(records) {
  const previousBySeries = new Map();
  const rows = records.map(record => {
    const key = `${record.market}:${record.price_type}`;
    const period = record.year * 4 + record.quarter;
    const previous = previousBySeries.get(key);
    const change = previous?.period === period - 1 && previous.price > 0
      ? ((record.price_per_sqm - previous.price) / previous.price) * 100
      : null;
    previousBySeries.set(key, { period, price: record.price_per_sqm });
    return { ...record, change };
  });
  document.getElementById('tableBody').innerHTML = rows.reverse().map(record => {
    const averageNegotiation =
      record.average_negotiation_pct == null
        ? '<span class="text-muted">–</span>'
        : `${record.average_negotiation_pct > 0 ? '+' : ''}` +
          `${record.average_negotiation_pct.toFixed(2)}%`;
    const changeLabel = record.change == null
      ? '<span class="text-muted">–</span>'
      : `<span class="${record.change >= 0 ? 'text-success' : 'text-danger'}">` +
        `${record.change >= 0 ? '▲' : '▼'} ${Math.abs(record.change).toFixed(1)}%</span>`;
    const quarter = `${['I', 'II', 'III', 'IV'][record.quarter - 1]} kw.`;
    return `<tr><td>${record.year}</td><td>${quarter}</td><td><span class="badge-market ${record.market}">${marketLabel(record.market)}</span></td><td><span class="badge-market badge-type ${record.price_type}">${priceTypeLabel(record.price_type)}</span></td><td class="mono">${fmtPLN(record.price_per_sqm)}</td><td>${averageNegotiation}</td><td>${changeLabel}</td></tr>`;
  }).join('');
}
function fmtPLN(v) { if (v == null) return '–'; return Math.round(v).toLocaleString('pl-PL'); }
function setState(name) {
  const states = {
    initial: 'initialState',
    loading: 'loadingState',
    error: 'errorState',
    results: 'resultsState',
  };
  Object.values(states).forEach(id => {
    document.getElementById(id).style.display = 'none';
  });
  document.getElementById(states[name]).style.display = 'block';
  if (name === 'results') {
    ['statsGrid', 'chartSection', 'tableSection']
      .forEach(id => document.getElementById(id).classList.remove('visible'));
  }
}
function showLoading(city) {
  setState('loading');
  document.getElementById('loadingCity').textContent = `Wczytywanie danych dla: ${city}`;
}
function showError(title, message) {
  setState('error');
  document.getElementById('errorTitle').textContent = title;
  document.getElementById('errorMsg').textContent = message;
}
let _tt = null;
function showToast(message, type = 'info') {
  const el = document.getElementById('toast');
  const icon = document.createElement('span');
  icon.textContent = { success: '✓', error: '✕', info: 'ℹ' }[type] || 'ℹ';
  el.className = `${type} show`;
  el.replaceChildren(icon, document.createTextNode(` ${message}`));
  if (_tt) clearTimeout(_tt);
  _tt = setTimeout(() => el.classList.remove('show'), 3200);
}
