// Shared by the search worker and the sliced fallback for local file previews.
const DisorderSearch = (() => {
    const SEARCH_TOKEN_SPLIT = /[\s\-_/,;:()'’]+/;

    function createIndex(schema) {
        return new MiniSearch({
            fields: schema.searchableFields,
            idField: '_id',
            storeFields: ['name'],
            tokenize: (text) => text.toLowerCase().split(SEARCH_TOKEN_SPLIT).filter(t => t.length > 1),
            searchOptions: {
                boost: schema.fieldBoosts || {},
                prefix: true,
                fuzzy: 0.2,
                combineWith: 'AND',
                weights: { fuzzy: 0.45, prefix: 0.75 },
            },
        });
    }

    function documentFor(record, id, fields) {
        const doc = { _id: id };
        for (const field of fields) {
            const value = record[field];
            doc[field] = Array.isArray(value) ? value.join(' ') : value || '';
        }
        return doc;
    }

    function search(index, query) {
        const queryLower = query.toLowerCase().trim();
        return index.search(query, {
            boostDocument: (_id, _term, storedFields) => {
                const nameLower = (storedFields?.name || '').toLowerCase();
                if (nameLower === queryLower) return 50;
                const coverage = queryLower.length / nameLower.length;
                if (nameLower.startsWith(queryLower)) return Math.max(3, 30 * coverage);
                if (nameLower.includes(queryLower)) return 1 + 2 * coverage;
                return 1;
            },
        }).map(({ id, score, match }) => ({ id, score, match }));
    }

    return { createIndex, documentFor, search };
})();
