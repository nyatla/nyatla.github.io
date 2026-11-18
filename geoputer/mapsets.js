const search = document.querySelector('#mapset-search');
const rows = [...document.querySelectorAll('#catalog-body tr')];
const count = document.querySelector('#catalog-count');
let locale = window.GaluchatLocale?.locale || 'ja';

function updateCount(visible) {
  count.textContent = locale === 'ja'
    ? `${visible}件 / 全${rows.length}件`
    : `${visible} of ${rows.length} mapsets`;
}

function updateLocale(event) {
  locale = event.detail.locale;
  search.placeholder = search.dataset[locale === 'ja' ? 'placeholderJa' : 'placeholderEn'];
  updateCount(rows.filter((row) => !row.hidden).length);
}

if (search && count) {
  window.addEventListener('machml:localechange', updateLocale);
  search.placeholder = search.dataset[locale === 'ja' ? 'placeholderJa' : 'placeholderEn'];
  updateCount(rows.length);
  search.addEventListener('input', () => {
    const term = search.value.trim().toLocaleLowerCase();
    let visible = 0;
    for (const row of rows) {
      const searchable = [...row.cells].slice(0, 3).map((cell) => cell.textContent).join(' ');
      row.hidden = !searchable.toLocaleLowerCase().includes(term);
      if (!row.hidden) visible++;
    }
    updateCount(visible);
  });
}
