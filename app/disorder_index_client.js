// Keep only a small batch of searchable fields in transit. The UI retains the
// records for facets and cards, and the worker retains the full-text index.
async function buildDisorderIndex(records, schema, onFailure) {
    if (location.protocol === 'file:' || typeof Worker === 'undefined') {
        await loadBrowserScript('https://cdn.jsdelivr.net/npm/minisearch@7.1.1/dist/umd/index.min.js');
        const index = DisorderSearch.createIndex(schema);
        let id = 0;
        await BrowsePagination.addInSlices(records, record => {
            index.add(DisorderSearch.documentFor(record, id++, schema.searchableFields));
        });
        return query => DisorderSearch.search(index, query);
    }

    const worker = new Worker('disorder_search_worker.js');
    const pending = new Map();
    let nextId = 0;
    worker.onmessage = ({ data }) => {
        const request = pending.get(data.id);
        pending.delete(data.id);
        request.resolve(data.matches);
    };
    function fail(error) {
        worker.terminate();
        for (const request of pending.values()) request.reject(error);
        pending.clear();
        onFailure(error);
    }
    worker.onerror = event => fail(new Error(event.message || 'Search worker failed'));
    worker.onmessageerror = () => fail(new Error('Unreadable search worker response'));

    function request(message) {
        return new Promise((resolve, reject) => {
            const id = ++nextId;
            pending.set(id, { resolve, reject });
            worker.postMessage({ ...message, id });
        });
    }

    await request({ type: 'init', schema });
    const batchSize = 128;
    for (let start = 0; start < records.length; start += batchSize) {
        const documents = records.slice(start, start + batchSize).map((record, offset) =>
            DisorderSearch.documentFor(record, start + offset, schema.searchableFields));
        await request({ type: 'add', documents });
    }
    return query => request({ type: 'search', query });
}

function loadBrowserScript(src) {
    return new Promise((resolve, reject) => {
        const script = document.createElement('script');
        script.onload = resolve;
        script.onerror = () => reject(new Error(`Could not load ${src}`));
        script.src = src;
        document.head.appendChild(script);
    });
}
