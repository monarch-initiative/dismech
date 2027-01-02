/**
 * Tests for app/browse_pagination.js, the paging and incremental-indexing
 * rules of the disorder browser (#20893).
 *
 * Run with: node --test tests/js/browse_pagination.test.mjs
 */

import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { runInNewContext } from 'node:vm';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const require = createRequire(import.meta.url);
const { addInSlices, facetWindow, pageSlice, rangeLabel, yieldToBrowser } =
    require('../../app/browse_pagination.js');
const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');

describe('pageSlice', () => {
    it('shows the first page of a long result set', () => {
        assert.deepEqual(pageSlice(4539, 1, 25), { page: 1, pageCount: 182, start: 0, end: 25 });
    });

    it('shows a short last page', () => {
        assert.deepEqual(pageSlice(4539, 182, 25), { page: 182, pageCount: 182, start: 4525, end: 4539 });
    });

    it('clamps a page past the end to the last page, never an empty one', () => {
        // A filter that shrinks the matches while the reader is on page 40.
        assert.deepEqual(pageSlice(30, 40, 25), { page: 2, pageCount: 2, start: 25, end: 30 });
    });

    it('clamps a page below 1, and a non-number, to the first page', () => {
        assert.equal(pageSlice(100, 0, 25).page, 1);
        assert.equal(pageSlice(100, -3, 25).page, 1);
        assert.equal(pageSlice(100, Number('x'), 25).page, 1);
    });

    it('has one empty page when nothing matches', () => {
        assert.deepEqual(pageSlice(0, 1, 25), { page: 1, pageCount: 1, start: 0, end: 0 });
    });

    it('fits an exact multiple of the page size', () => {
        assert.deepEqual(pageSlice(50, 2, 25), { page: 2, pageCount: 2, start: 25, end: 50 });
    });
});

describe('rangeLabel', () => {
    it('labels the range 1-based and inclusive, with thousands separators', () => {
        assert.equal(rangeLabel(pageSlice(4539, 1, 25), 4539), '1–25 of 4,539');
        assert.equal(rangeLabel(pageSlice(4539, 182, 25), 4539), '4,526–4,539 of 4,539');
    });

    it('labels an empty set', () => {
        assert.equal(rangeLabel(pageSlice(0, 1, 25), 0), '0 of 0');
    });
});

describe('facetWindow', () => {
    const entries = Array.from({ length: 200 }, (_, i) => [`Drug ${i}`, 200 - i]);

    it('draws only the first `shown` values and counts the rest', () => {
        const { visible, matched, remaining } = facetWindow(entries, { shown: 8 });
        assert.equal(visible.length, 8);
        assert.equal(visible[0][0], 'Drug 0');
        assert.equal(matched, 200);
        assert.equal(remaining, 192);
    });

    it('filters case-insensitively before capping', () => {
        const { visible, matched, remaining } = facetWindow(entries, { query: 'drug 1', shown: 8 });
        // Drug 1, Drug 10-19, Drug 100-199: 1 + 10 + 100.
        assert.equal(matched, 111);
        assert.equal(visible.length, 8);
        assert.ok(visible.every(([v]) => v.toLowerCase().includes('drug 1')));
        assert.equal(remaining, 103);
    });

    it('keeps a checked value visible past the cap and outside the query', () => {
        const active = new Set(['Drug 150']);
        const capped = facetWindow(entries, { shown: 8, active });
        assert.deepEqual(capped.visible.map(([v]) => v).slice(-1), ['Drug 150']);
        assert.equal(capped.visible.length, 9);

        const filtered = facetWindow(entries, { query: 'drug 2', shown: 8, active });
        assert.ok(filtered.visible.some(([v]) => v === 'Drug 150'));
    });

    it('does not draw a checked value twice', () => {
        const { visible } = facetWindow(entries, { shown: 8, active: new Set(['Drug 3']) });
        assert.equal(visible.filter(([v]) => v === 'Drug 3').length, 1);
        assert.equal(visible.length, 8);
    });

    it('draws a checked value with no current matches at a count of 0', () => {
        // Another filter left no match carrying 'Gone', so it is missing from the
        // counts; it must still be drawn so it can be unchecked.
        const { visible } = facetWindow(entries, { shown: 8, active: new Set(['Gone', 'Drug 2']) });
        assert.deepEqual(visible.filter(([v]) => v === 'Gone'), [['Gone', 0]]);
        assert.equal(visible.filter(([v]) => v === 'Drug 2').length, 1);
        assert.equal(visible.length, 9);
    });

    it('reports no matches for a query nothing contains', () => {
        const { visible, matched, remaining } = facetWindow(entries, { query: 'zzz', shown: 8 });
        assert.deepEqual([visible.length, matched, remaining], [0, 0, 0]);
    });
});

describe('addInSlices', () => {
    it('adds every item, in order, yielding between slices', async () => {
        // A fake clock that advances 1 ms per reading: with a 3 ms budget a slice
        // holds a few items, so ten items take several slices.
        let t = 0;
        const added = [];
        let yields = 0;
        const slices = await addInSlices([...Array(10).keys()], (x) => added.push(x), {
            sliceMs: 3,
            now: () => t++,
            yieldFn: async () => { yields += 1; },
        });
        assert.deepEqual(added, [...Array(10).keys()]);
        assert.ok(slices > 1, `expected several slices, got ${slices}`);
        assert.equal(yields, slices - 1, 'no yield after the last slice');
    });

    it('still makes progress when one item overruns the budget', async () => {
        let t = 0;
        const added = [];
        const slices = await addInSlices(['a', 'b', 'c'], (x) => { added.push(x); t += 100; }, {
            sliceMs: 5,
            now: () => t,
            yieldFn: async () => {},
        });
        assert.deepEqual(added, ['a', 'b', 'c']);
        assert.equal(slices, 3);
    });

    it('does nothing, and never yields, for no items', async () => {
        let yields = 0;
        const slices = await addInSlices([], () => assert.fail('add called'), {
            yieldFn: async () => { yields += 1; },
        });
        assert.equal(slices, 0);
        assert.equal(yields, 0);
    });

    it('yields to the event loop with the default yield', async () => {
        // The default yield must actually resolve outside a browser too.
        await yieldToBrowser();
    });
});

// app/index.html, app/models/index.html and app/discussions/index.html each
// carry their own copy of the browser script. The models and discussions copies
// missed #20893's paging until a follow-up, so these checks cover all three.
const BROWSERS = [
    ['index.html', 'browse_pagination.js'],
    [join('models', 'index.html'), '../browse_pagination.js'],
    [join('discussions', 'index.html'), '../browse_pagination.js'],
];

for (const [rel, src] of BROWSERS) {
    describe(`app/${rel} uses these helpers`, () => {
        const html = readFileSync(join(root, 'app', rel), 'utf-8');

        it('loads browse_pagination.js before the page script', () => {
            const helper = html.indexOf(`<script src="${src}"></script>`);
            const pageScript = html.indexOf('class FacetedSearch');
            assert.ok(helper > 0, `${src} is not loaded`);
            assert.ok(helper < pageScript, `${src} loads after the page script`);
        });

        it('draws one page of cards, not every match', () => {
            assert.match(html, /results\.slice\(slice\.start, slice\.end\)\.forEach/);
            assert.doesNotMatch(html, /results\.forEach\(record =>/);
        });

        it('keeps index construction off the foreground task', () => {
            if (rel === 'index.html') {
                assert.doesNotMatch(html, /<script src="data.js"/);
                assert.match(html, /buildDisorderIndex\(this.data/);
                return;
            }
            assert.match(html, /BrowsePagination\.addInSlices\(documents/);
            assert.doesNotMatch(html, /miniSearch\.addAll\(/);
        });

        it('has the screen-reader announcer the results code writes to', () => {
            assert.match(html, /id="resultsAnnouncer"[^>]*aria-live="polite"/);
        });
    });
}

describe('asynchronous disorder search', () => {
    const html = readFileSync(join(root, 'app/index.html'), 'utf8');
    const script = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)]
        .map(match => match[1]).find(source => source.includes('class FacetedSearch'));
    const Browser = runInNewContext(script + '\nFacetedSearch', { document: { addEventListener() {} } });

    it('ignores an old worker reply after another query or a clear', async () => {
        const pending = new Map();
        const rendered = [];
        const browser = Object.assign(Object.create(Browser.prototype), {
            indexReady: true, queryVersion: 0,
            searchIndex: query => new Promise(resolve => pending.set(query, resolve)),
            render() { rendered.push(this.searchQuery); },
        });
        const first = browser.setQuery('diabetes');
        const second = browser.setQuery('asthma');
        pending.get('asthma')([{ id: 2 }]);
        await second;
        pending.get('diabetes')([{ id: 1 }]);
        await first;
        assert.deepEqual(browser.matches, [{ id: 2 }]);

        const third = browser.setQuery('asth');
        await browser.setQuery('');
        pending.get('asth')([{ id: 2 }]);
        await third;
        assert.deepEqual(rendered, ['asthma', '']);
        assert.equal(browser.matches.length, 0);
    });
});

// The methods of the page's FacetedSearch class, keyed by name, with comment
// lines dropped and each line trimmed, so only the code is compared.
function browserMethods(html) {
    const out = {};
    let name = null;
    let body = [];
    for (const line of html.split('\n')) {
        const head = line.match(/^ {12}(?:async )?([A-Za-z]\w*)\([^)]*\) \{$/);
        if (head) {
            if (name) out[name] = body.join('\n');
            name = head[1];
            body = [];
        } else if (name && /^ {8}\}$/.test(line)) {
            out[name] = body.join('\n');
            name = null;
        } else if (name && !/^\s*\/\//.test(line)) {
            body.push(line.trim());
        }
    }
    return out;
}

describe('the three browsers share the browsing rules', () => {
    // compareNames and the card renderer differ on purpose: each page orders
    // and draws its own kind of entry. renderResults holds the paging, so it is
    // compared too, once each page's own sort options, entry noun and card
    // function name are set aside. The disorder browser also loads a preview
    // and delegates searches to its worker.
    const PAGE_SPECIFIC = new Set(['compareNames']);
    const isCard = (name) => /^render[A-Z]\w*Card$/.test(name);
    const withoutLabels = (code) => code
        .split('\n')
        .filter((line) => !line.includes('<option'))
        .join('\n')
        .replace(/\b(disorder|model|discussion)(s?)\b/g, 'ENTRY$2')
        .replace(/\brender[A-Z]\w*Card\b/g, 'renderCARD');
    const [first, ...rest] = BROWSERS.map(([rel]) => {
        const methods = browserMethods(readFileSync(join(root, 'app', rel), 'utf-8'));
        methods.renderResults = withoutLabels(methods.renderResults || '');
        return [rel, methods];
    });
    const shared = Object.keys(rest[0][1]).filter((name) => !PAGE_SPECIFIC.has(name) && !isCard(name));
    const workerSpecific = new Set([
        'constructor', 'init', 'waitForData', 'buildSearchIndex', 'computeFacetCounts',
        'filter', 'render', 'renderResults', 'bindEvents',
    ]);

    it('keeps the two in-page index browsers in sync', () => {
        for (const name of shared) assert.equal(rest[0][1][name], rest[1][1][name], name);
    });

    for (const [rel, methods] of rest) {
        it(`app/${rel} matches the disorder browser outside its worker and preview integration`, () => {
            for (const name of shared.filter(name => !workerSpecific.has(name))) {
                assert.equal(methods[name], first[1][name], name);
            }
        });
    }
});
