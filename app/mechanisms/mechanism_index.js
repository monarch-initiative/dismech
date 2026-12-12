// Data rules for the mechanism browser (issue #21191).
//
// app/mechanisms/data.js is compact: modules and module nodes are records,
// while diseases and their pathophysiology nodes are index tables. Everything
// that turns that into what the page shows -- one result per disease node,
// counts, facets, ordering, the disease list under a module node -- lives
// here, outside the inline page script, so tests/js/mechanism_index.test.mjs
// can exercise it under Node.
(function (root, factory) {
    const api = factory();
    if (typeof module === 'object' && module.exports) {
        module.exports = api;
    }
    root.MechanismIndex = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
    const KIND_LABELS = {
        module: 'Module',
        module_node: 'Module node',
        disease_node: 'Disease node',
    };

    // Curated module content first. Used by the default ordering only.
    const KIND_TIER = { module: 0, module_node: 0, disease_node: 1 };

    const SHARED_BUCKETS = [
        'No disease yet',
        '1 disease',
        '2–5 diseases',
        '6–20 diseases',
        '21–100 diseases',
        'More than 100 diseases',
    ];

    // In the order the page shows them. `prefix` is the anchor the rendered
    // disease or module page gives a model card of that group.
    const MODEL_GROUPS = [
        { key: 'animal', label: 'Animal', prefix: 'animal-model' },
        { key: 'in_vitro', label: 'In vitro', prefix: 'experimental-model' },
        { key: 'computational', label: 'Computational', prefix: 'computational-model' },
    ];
    const HAS_MODELS = 'Has models';
    const NO_MODELS = 'No models';

    const LINKED = 'Linked to a module';
    const NOT_LINKED = 'Not linked';

    const FACETS = [
        { field: 'kindLabel', label: 'Kind', order: Object.values(KIND_LABELS) },
        { field: 'linked', label: 'Disease node', order: [LINKED, NOT_LINKED] },
        { field: 'hasModels', label: 'Models', order: [HAS_MODELS, NO_MODELS] },
        { field: 'shared', label: 'Module or module node shared by', order: SHARED_BUCKETS },
        { field: 'scalesSeen', label: 'Biological scale' },
        { field: 'categories', label: 'Module category' },
        { field: 'collections', label: 'Module collection' },
    ];

    // INFECTIOUS_DISEASE -> "Infectious disease"
    function humanize(value) {
        const text = String(value || '').replace(/_/g, ' ').toLowerCase();
        return text.charAt(0).toUpperCase() + text.slice(1);
    }

    function sharedBucket(count) {
        if (count === 0) return SHARED_BUCKETS[0];
        if (count === 1) return SHARED_BUCKETS[1];
        if (count <= 5) return SHARED_BUCKETS[2];
        if (count <= 20) return SHARED_BUCKETS[3];
        if (count <= 100) return SHARED_BUCKETS[4];
        return SHARED_BUCKETS[5];
    }

    // Must agree with anchor_slug() in src/dismech/export/mechanisms_export.py,
    // which writes the anchor out wherever this would get it wrong.
    function anchorSlug(name) {
        return String(name).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '') || 'item';
    }

    // Build the full result list: the modules and module nodes from
    // data.mechanisms, then one record per row of data.nodes. Returns
    // { records, byId, data }. `_instances` is [[nodeIndex, viaLabel]]: a
    // module's list is the union over its nodes, each instance remembering
    // which module node placed it.
    function prepare(data) {
        const byId = new Map();
        const records = data.mechanisms.slice();
        records.forEach((record) => byId.set(record.id, record));

        const diseaseNodes = data.nodes.map((node, nodeIndex) => {
            const disease = data.diseases[node[0]];
            const scale = node[2] ? humanize(data.scales[node[2]]) : '';
            const record = {
                id: `d:${disease[1]}#${node[1]}`,
                kind: 'disease_node',
                label: node[1],
                desc: node[3] || '',
                disease: disease[0],
                slug: disease[1],
                anchor: node[5] || anchorSlug(node[1]),
                conforms: [],
                _node: nodeIndex,
                _instances: [],
                _models: (node[4] || []).map(([model, rel]) => ({ model, rel, node: -1, via: '' })),
                kindLabel: KIND_LABELS.disease_node,
                diseaseCount: 1,
                nodeCount: 0,
                scalesSeen: scale ? [scale] : [],
            };
            // Two nodes of one disease can share a name; the first keeps the id.
            if (!byId.has(record.id)) byId.set(record.id, record);
            return record;
        });

        records.forEach((record) => {
            if (record.kind === 'module_node') {
                record._instances = (record.inst || []).map((nodeIndex) => [nodeIndex, '']);
                // The module's own models for this node, then those of every
                // disease node linked to it (`node` says which).
                record._models = (record.models || []).map(([model, rel]) => ({ model, rel, node: -1, via: '' }));
                record._instances.forEach(([nodeIndex]) => {
                    diseaseNodes[nodeIndex].conforms.push(record);
                    (data.nodes[nodeIndex][4] || []).forEach(([model, rel]) => {
                        record._models.push({ model, rel, node: nodeIndex, via: '' });
                    });
                });
            }
        });
        records.forEach((record) => {
            if (record.kind === 'module') {
                record._instances = [];
                record._models = [];
                (record.nodes || []).forEach((nodeId) => {
                    const child = byId.get(nodeId);
                    if (!child) return;
                    child._instances.forEach(([nodeIndex]) => record._instances.push([nodeIndex, child.label]));
                    child._models.forEach((link) => record._models.push({ ...link, via: child.label }));
                });
            }
            const diseases = new Set();
            const scales = new Set();
            record._instances.forEach(([nodeIndex]) => {
                const node = data.nodes[nodeIndex];
                diseases.add(node[0]);
                if (node[2]) scales.add(humanize(data.scales[node[2]]));
            });
            if (record.scale) scales.add(humanize(data.scales[record.scale]));
            record.kindLabel = KIND_LABELS[record.kind] || record.kind;
            record.diseaseCount = diseases.size;
            record.nodeCount = record._instances.length;
            record.shared = sharedBucket(diseases.size);
            record.scalesSeen = [...scales].sort();
            record.categories = (record.cats || []).map(humanize);
            record.collections = record.colls || [];
        });

        // A disease node is filed under the categories and collections of the
        // modules it conforms to, so those filters reach it too.
        diseaseNodes.forEach((record) => {
            const categories = new Set();
            const collections = new Set();
            record.conforms.forEach((moduleNode) => {
                moduleNode.categories.forEach((value) => categories.add(value));
                moduleNode.collections.forEach((value) => collections.add(value));
            });
            record.categories = [...categories].sort();
            record.collections = [...collections].sort();
            record.linked = record.conforms.length ? LINKED : NOT_LINKED;
        });

        const all = records.concat(diseaseNodes);
        all.forEach((record, index) => {
            record._index = index;
            record.modelCount = new Set(record._models.map((link) => link.model)).size;
            record.hasModels = record.modelCount ? HAS_MODELS : NO_MODELS;
        });
        return { records: all, byId, data };
    }

    // The text the search index holds for one record. A module or module node
    // also holds the names curators gave the disease nodes under it; a disease
    // node holds its disease and the module nodes it conforms to.
    function toDocument(record, data) {
        if (record.kind === 'disease_node') {
            return {
                _id: record._index,
                label: record.label,
                disease: record.disease,
                module_name: record.conforms.map((m) => `${m.label} ; ${m.module_name}`).join(' ; '),
                description: record.desc,
                node_names: '',
            };
        }
        const names = new Set();
        record._instances.forEach(([nodeIndex]) => names.add(data.nodes[nodeIndex][1]));
        return {
            _id: record._index,
            label: record.label,
            disease: '',
            module_name: record.module_name || '',
            description: record.desc || '',
            node_names: [...names].join(' ; '),
        };
    }

    const SEARCH_FIELDS = ['label', 'module_name', 'disease', 'description', 'node_names'];
    const SEARCH_BOOSTS = { label: 10, module_name: 4, disease: 3, description: 2, node_names: 1 };

    // How much a record's own name answers the query, on top of the index's
    // score. An exact name wins outright; curated module content gets a lift
    // over a disease node that scores the same; and a module node no disease
    // conforms to yet drops below one that leads somewhere.
    function documentBoost(record, queryLower) {
        const label = record.label.toLowerCase();
        let boost = 1;
        if (label === queryLower) {
            boost = 50;
        } else if (label.startsWith(queryLower)) {
            boost = Math.max(3, 30 * (queryLower.length / label.length));
        } else if (label.includes(queryLower)) {
            boost = 1 + 2 * (queryLower.length / label.length);
        }
        return boost * (KIND_TIER[record.kind] === 0 ? 1.5 : 1) * (record.diseaseCount ? 1 : 0.5);
    }

    function valuesOf(record, field) {
        const value = record[field];
        if (Array.isArray(value)) return value;
        return value ? [value] : [];
    }

    // `active` maps a facet field to a Set of checked values. Values within a
    // facet are alternatives; facets combine. `skip` leaves one facet out.
    function passesFacets(record, active, skip) {
        for (const [field, wanted] of Object.entries(active)) {
            if (field === skip || !wanted || wanted.size === 0) continue;
            if (!valuesOf(record, field).some((value) => wanted.has(value))) return false;
        }
        return true;
    }

    // Counts for each facet over the records that pass every *other* facet,
    // so checking one value does not zero out its neighbours.
    function facetCounts(records, active) {
        const counts = {};
        FACETS.forEach(({ field }) => {
            const tally = new Map();
            records.forEach((record) => {
                if (!passesFacets(record, active, field)) return;
                valuesOf(record, field).forEach((value) => tally.set(value, (tally.get(value) || 0) + 1));
            });
            counts[field] = tally;
        });
        return counts;
    }

    // [value, count] pairs in display order: the facet's fixed order where it
    // has one, otherwise most common first.
    function facetEntries(facet, tally) {
        const entries = [...tally.entries()];
        if (facet.order) {
            const position = new Map(facet.order.map((value, index) => [value, index]));
            return entries.sort((a, b) => (position.get(a[0]) ?? 99) - (position.get(b[0]) ?? 99));
        }
        return entries.sort((a, b) => b[1] - a[1] || String(a[0]).localeCompare(String(b[0])));
    }

    const SORTS = {
        relevance: (a, b) => (b._score || 0) - (a._score || 0) || b.diseaseCount - a.diseaseCount,
        curated: (a, b) =>
            KIND_TIER[a.kind] - KIND_TIER[b.kind] ||
            b.diseaseCount - a.diseaseCount ||
            a.label.localeCompare(b.label) ||
            a.id.localeCompare(b.id),
        diseases: (a, b) => b.diseaseCount - a.diseaseCount || a.label.localeCompare(b.label),
        name: (a, b) => a.label.localeCompare(b.label) || a.id.localeCompare(b.id),
    };

    function sortRecords(records, sortBy) {
        return records.slice().sort(SORTS[sortBy] || SORTS.curated);
    }

    // The disease list under a module or module node: one entry per disease,
    // alphabetical, each with the nodes that put it there.
    function groupInstances(record, data) {
        const groups = new Map();
        record._instances.forEach(([nodeIndex, via]) => {
            const node = data.nodes[nodeIndex];
            const disease = data.diseases[node[0]];
            if (!groups.has(node[0])) {
                groups.set(node[0], { name: disease[0], slug: disease[1], nodes: [] });
            }
            groups.get(node[0]).nodes.push({
                name: node[1],
                anchor: node[5] || anchorSlug(node[1]),
                via: via || '',
            });
        });
        return [...groups.values()].sort((a, b) => a.name.localeCompare(b.name));
    }

    // The models under one result, split into animal, in vitro and
    // computational (empty groups left out). One entry per model, with every
    // node that links it: `where` is the disease or module the model is
    // curated in, and each of `nodes` says which node it informs and how.
    function groupModels(record, data) {
        const byModel = new Map();
        record._models.forEach((link) => {
            const row = data.models[link.model];
            if (!byModel.has(link.model)) {
                const owner = row[2];
                const inModule = typeof owner === 'string';
                const group = MODEL_GROUPS[row[0]];
                byModel.set(link.model, {
                    group: row[0],
                    name: row[1],
                    anchor: `${group.prefix}-${row[3] || anchorSlug(row[1])}`,
                    inModule,
                    where: inModule ? '' : data.diseases[owner][0],
                    slug: inModule ? owner : data.diseases[owner][1],
                    nodes: [],
                });
            }
            byModel.get(link.model).nodes.push({
                name: link.node >= 0 ? data.nodes[link.node][1] : '',
                via: link.via,
                relationship: link.rel ? humanize(data.relationships[link.rel]) : '',
            });
        });
        const models = [...byModel.values()].sort((a, b) =>
            Number(b.inModule) - Number(a.inModule) || a.where.localeCompare(b.where) || a.name.localeCompare(b.name));
        return MODEL_GROUPS
            .map((group, index) => ({ key: group.key, label: group.label, models: models.filter((m) => m.group === index) }))
            .filter((group) => group.models.length);
    }

    // Up to `limit` disease-node names under a record that contain a query
    // word. Shown when a result matched through those names and not through
    // its own, so the reader can see why it is there.
    function matchingNodeNames(record, data, queryWords, limit) {
        const found = [];
        const seen = new Set();
        for (const [nodeIndex] of record._instances) {
            const name = data.nodes[nodeIndex][1];
            const lower = name.toLowerCase();
            if (seen.has(lower) || !queryWords.some((word) => lower.includes(word))) continue;
            seen.add(lower);
            found.push(name);
            if (found.length >= limit) break;
        }
        return found;
    }

    return {
        FACETS,
        HAS_MODELS,
        MODEL_GROUPS,
        NO_MODELS,
        KIND_LABELS,
        LINKED,
        NOT_LINKED,
        SEARCH_BOOSTS,
        SEARCH_FIELDS,
        SHARED_BUCKETS,
        anchorSlug,
        documentBoost,
        facetCounts,
        facetEntries,
        groupInstances,
        groupModels,
        humanize,
        matchingNodeNames,
        passesFacets,
        prepare,
        sharedBucket,
        sortRecords,
        toDocument,
    };
});
