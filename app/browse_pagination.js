// Paging and incremental-indexing helpers for the disorder browser (#20893).
//
// The browser used to render a card for every disorder and build the whole
// search index in one task before the page answered a tap. These helpers keep
// the rules that replace that behaviour out of the inline page script, so
// tests/js/browse_pagination.test.mjs can exercise them under Node.
(function (root, factory) {
    const api = factory();
    if (typeof module === 'object' && module.exports) {
        module.exports = api;
    }
    root.BrowsePagination = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
    // Which slice of `total` results page `page` (1-based) shows. The page is
    // clamped into range, so a result set that shrinks under the current page
    // lands on its last page instead of an empty one.
    function pageSlice(total, page, pageSize) {
        const size = Math.max(1, Math.floor(pageSize) || 1);
        const pageCount = Math.max(1, Math.ceil(total / size));
        const requested = Math.floor(page) || 1;
        const current = Math.min(Math.max(1, requested), pageCount);
        const start = Math.min((current - 1) * size, total);
        const end = Math.min(start + size, total);
        return { page: current, pageCount, start, end };
    }

    // "1–25 of 4,539": the shown range, 1-based and inclusive, then the total.
    function rangeLabel(slice, total) {
        const fmt = (n) => n.toLocaleString('en-US');
        if (total === 0) return '0 of 0';
        return `${fmt(slice.start + 1)}–${fmt(slice.end)} of ${fmt(total)}`;
    }

    // Which facet values to draw. `entries` is [value, count] pairs, already
    // ordered. A `query` keeps the values containing it (case-insensitive);
    // `shown` caps how many are drawn. A value in `active` (a Set of checked
    // values) is always drawn, even past the cap or outside the query, so a
    // checked box can always be unchecked where it was checked. That includes
    // a checked value no current match carries (other filters took its count
    // to zero), which is drawn with a count of 0.
    function facetWindow(entries, { query = '', shown, active } = {}) {
        const needle = query.trim().toLowerCase();
        const matched = needle
            ? entries.filter(([value]) => String(value).toLowerCase().includes(needle))
            : entries;
        const visible = matched.slice(0, shown);
        if (active && active.size) {
            const drawn = new Set(visible.map(([value]) => value));
            for (const entry of entries) {
                if (active.has(entry[0]) && !drawn.has(entry[0])) {
                    visible.push(entry);
                    drawn.add(entry[0]);
                }
            }
            for (const value of active) {
                if (!drawn.has(value)) {
                    visible.push([value, 0]);
                }
            }
        }
        return {
            visible,
            matched: matched.length,
            remaining: Math.max(0, matched.length - shown),
        };
    }

    // Hand control back to the browser, and resume only once everything else
    // waiting has run: taps, scrolling, painting, and the page's own timers
    // (the search box waits on one). scheduler.postTask at background priority
    // does that. scheduler.yield() is the wrong tool here: it resumes *ahead*
    // of other queued tasks, so timers starved until the whole index was
    // built. Elsewhere, a MessageChannel message, which background tabs do not
    // throttle the way they throttle chained setTimeout calls (to about one
    // per second).
    function yieldToBrowser() {
        const sched = typeof globalThis !== 'undefined' ? globalThis.scheduler : undefined;
        if (sched && typeof sched.postTask === 'function') {
            return sched.postTask(() => {}, { priority: 'background' });
        }
        return new Promise((resolve) => {
            const channel = new MessageChannel();
            channel.port1.onmessage = () => {
                channel.port1.close();
                resolve();
            };
            channel.port2.postMessage(null);
        });
    }

    // Call add(item) for every item, yielding between slices of at most
    // `sliceMs` milliseconds. A fixed chunk size would be too small on a fast
    // machine and too large on a throttled phone; a time budget is neither.
    // The default, 40 ms, stays under the 50 ms at which browsers count a task
    // as long, while wasting less time between slices than a shorter budget.
    // Every slice adds at least one item, so the loop always makes progress.
    async function addInSlices(items, add, options = {}) {
        const sliceMs = options.sliceMs ?? 40;
        const now = options.now ?? (() => performance.now());
        const yieldFn = options.yieldFn ?? yieldToBrowser;
        let i = 0;
        let slices = 0;
        while (i < items.length) {
            const deadline = now() + sliceMs;
            do {
                add(items[i]);
                i += 1;
            } while (i < items.length && now() < deadline);
            slices += 1;
            if (i < items.length) {
                await yieldFn();
            }
        }
        return slices;
    }

    // Use the same numeric, case-insensitive order at build time and in the UI.
    const collator = new Intl.Collator('en', { sensitivity: 'base', numeric: true });
    const compareDisorderNames = (a, b) => collator.compare(a.name || '', b.name || '');

    function facetCounts(records, facets) {
        const counts = {};
        for (const { field } of facets) {
            const values = Object.create(null);
            for (const record of records) {
                const raw = record[field];
                for (const value of Array.isArray(raw) ? raw : [raw]) {
                    if (value) values[value] = (values[value] || 0) + 1;
                }
            }
            counts[field] = values;
        }
        return counts;
    }

    return {
        pageSize: 25, facetLimit: 8, compareDisorderNames, facetCounts,
        addInSlices, facetWindow, pageSlice, rangeLabel, yieldToBrowser,
    };
});
