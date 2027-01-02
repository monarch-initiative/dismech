// Load MiniSearch here so the first page of links does not depend on the CDN.
importScripts('https://cdn.jsdelivr.net/npm/minisearch@7.1.1/dist/umd/index.min.js', 'disorder_search.js');

let index;
self.onmessage = ({ data }) => {
    if (data.type === 'init') index = DisorderSearch.createIndex(data.schema);
    if (data.type === 'add') index.addAll(data.documents);
    const matches = data.type === 'search' ? DisorderSearch.search(index, data.query) : null;
    self.postMessage({ id: data.id, matches });
};
