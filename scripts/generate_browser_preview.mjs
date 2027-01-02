// Build from the same exported data and schema that the full browser loads.
import { readFileSync, writeFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const app = new URL('../app/', import.meta.url);
const context = { window: { dispatchEvent() {} }, Event };
for (const file of ['schema.js', 'data.js', 'browse_pagination.js']) {
    runInNewContext(readFileSync(new URL(file, app), 'utf8'), context);
}
const { searchData: records, searchSchema: schema } = context.window;
const { pageSize, facetLimit, compareDisorderNames, facetCounts } = context.BrowsePagination;
const counts = facetCounts(records, schema.facets);
for (const field of Object.keys(counts)) {
    const ranked = Object.entries(counts[field]).sort((a, b) => b[1] - a[1]);
    counts[field] = Object.fromEntries(ranked.slice(0, facetLimit));
}
const preview = {
    total: records.length,
    records: records.sort(compareDisorderNames).slice(0, pageSize),
    counts,
};
writeFileSync(new URL('first_page.js', app), `window.disorderFirstPage = ${JSON.stringify(preview, null, 2)};\n`);
