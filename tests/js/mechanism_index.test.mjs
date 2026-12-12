/**
 * Tests for the mechanism browser's data rules (app/mechanisms/mechanism_index.js).
 *
 * They run on a small hand-written payload in the shape
 * src/dismech/export/mechanisms_export.py writes, so they need no built data.js.
 *
 * Run with: node --test tests/js/mechanism_index.test.mjs
 */

import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const M = require('../../app/mechanisms/mechanism_index.js');

function payload() {
    return {
        scales: ['', 'MOLECULAR', 'CELLULAR', 'TISSUE', 'ORGANISM'],
        diseases: [['Liver Cirrhosis', 'Liver_Cirrhosis'], ['Asthma', 'Asthma'], ['Systemic Sclerosis', 'Systemic_Sclerosis']],
        model_groups: ['animal', 'in_vitro', 'computational'],
        relationships: ['', 'RECAPITULATES', 'PARTIALLY_RECAPITULATES'],
        nodes: [
            [0, 'Hepatic Stellate Cell Activation', 2, 'Stellate cells become myofibroblasts.', [[1, 1], [2, 2]]],
            [1, 'Airway Remodeling', 3, '', []],
            [2, 'Dermal Fibroblast Activation', 2, '', [[3, 0]]],
            [2, 'Straße Signalling', 1, '', [[3, 1]], 'strasse-signalling'],
            [2, 'Dermal Fibroblast Activation', 0, 'A second node with the same name.', []],
        ],
        models: [
            [1, 'Scar-in-a-Jar assay', 'fibrotic_response'],
            [0, 'CCl4 mouse', 0],
            [1, 'LX-2 stellate cell line', 0],
            [2, 'Skin fibrosis ODE model', 2],
        ],
        mechanisms: [
            { id: 'fibrotic_response', kind: 'module', label: 'Conserved Fibrotic Response Module', module: 'fibrotic_response',
              nodes: ['fibrotic_response#Mesenchymal Cell Activation', 'fibrotic_response#Matrix Deposition'],
              cats: ['INFECTIOUS_DISEASE'], colls: ['Hallmarks of Scarring'] },
            { id: 'fibrotic_response#Mesenchymal Cell Activation', kind: 'module_node', label: 'Mesenchymal Cell Activation',
              module: 'fibrotic_response', module_name: 'Conserved Fibrotic Response Module', scale: 2, inst: [0, 2, 3],
              models: [[0, 1]],
              cats: ['INFECTIOUS_DISEASE'], colls: ['Hallmarks of Scarring'] },
            { id: 'fibrotic_response#Matrix Deposition', kind: 'module_node', label: 'Matrix Deposition',
              module: 'fibrotic_response', module_name: 'Conserved Fibrotic Response Module', inst: [] },
        ],
        metrics: {},
    };
}

const NODE = 'fibrotic_response#Mesenchymal Cell Activation';

describe('prepare', () => {
    const { records, byId } = M.prepare(payload());

    it('makes one result per module, module node and disease node', () => {
        assert.deepEqual(records.map((r) => r.kind), [
            'module', 'module_node', 'module_node',
            'disease_node', 'disease_node', 'disease_node', 'disease_node', 'disease_node',
        ]);
        assert.deepEqual(records.map((r) => r._index), [0, 1, 2, 3, 4, 5, 6, 7]);
    });

    it('counts diseases, not nodes', () => {
        const node = byId.get(NODE);
        assert.equal(node.nodeCount, 3);
        assert.equal(node.diseaseCount, 2);
        assert.equal(node.shared, '2–5 diseases');
    });

    it('gives a module the union of its nodes, remembering which node placed each', () => {
        const module = byId.get('fibrotic_response');
        assert.equal(module.diseaseCount, 2);
        assert.deepEqual(module._instances.map((row) => row[1]),
            ['Mesenchymal Cell Activation', 'Mesenchymal Cell Activation', 'Mesenchymal Cell Activation']);
    });

    it('records scales and categories as readable labels', () => {
        assert.deepEqual(byId.get(NODE).scalesSeen, ['Cellular', 'Molecular']);
        assert.deepEqual(byId.get('fibrotic_response').categories, ['Infectious disease']);
    });

    it('files a module node nobody conforms to under "No disease yet"', () => {
        assert.equal(byId.get('fibrotic_response#Matrix Deposition').shared, 'No disease yet');
    });

    it('tells a disease node which module nodes it conforms to', () => {
        const linked = byId.get('d:Liver_Cirrhosis#Hepatic Stellate Cell Activation');
        assert.deepEqual(linked.conforms.map((m) => m.id), [NODE]);
        assert.equal(linked.linked, M.LINKED);
        assert.equal(linked.disease, 'Liver Cirrhosis');
        assert.deepEqual(linked.categories, ['Infectious disease']);
        assert.deepEqual(linked.collections, ['Hallmarks of Scarring']);
        const free = byId.get('d:Asthma#Airway Remodeling');
        assert.equal(free.linked, M.NOT_LINKED);
        assert.deepEqual(free.conforms, []);
    });

    it('keeps two same-named nodes of one disease as two results', () => {
        const same = records.filter((r) => r.label === 'Dermal Fibroblast Activation');
        assert.equal(same.length, 2);
        assert.equal(byId.get('d:Systemic_Sclerosis#Dermal Fibroblast Activation'), same[0]);
    });

    it('derives the page anchor from the node name unless the export supplies one', () => {
        assert.equal(byId.get('d:Asthma#Airway Remodeling').anchor, 'airway-remodeling');
        assert.equal(byId.get('d:Systemic_Sclerosis#Straße Signalling').anchor, 'strasse-signalling');
    });
});

describe('facets', () => {
    const { records } = M.prepare(payload());

    it('treats values in one facet as alternatives and facets as cumulative', () => {
        const active = { kindLabel: new Set(['Module', 'Disease node']), linked: new Set([M.NOT_LINKED]) };
        assert.deepEqual(records.filter((r) => M.passesFacets(r, active)).map((r) => r.label),
            ['Airway Remodeling', 'Dermal Fibroblast Activation']);
    });

    it('reaches disease nodes through the category of the module they conform to', () => {
        const active = { kindLabel: new Set(['Disease node']), categories: new Set(['Infectious disease']) };
        assert.equal(records.filter((r) => M.passesFacets(r, active)).length, 3);
    });

    it('counts a facet over records passing every other facet', () => {
        const active = { kindLabel: new Set(['Disease node']) };
        const counts = M.facetCounts(records, active);
        // The Kind facet still offers its other values...
        assert.equal(counts.kindLabel.get('Module node'), 2);
        // ...while the other facets count only disease nodes.
        assert.equal(counts.linked.get(M.LINKED), 3);
        assert.equal(counts.shared.size, 0);
    });

    it('lists a fixed-order facet in that order', () => {
        const counts = M.facetCounts(records, {});
        const shared = M.FACETS.find((facet) => facet.field === 'shared');
        assert.deepEqual(M.facetEntries(shared, counts.shared).map(([value]) => value),
            ['No disease yet', '2–5 diseases']);
    });
});

describe('ordering', () => {
    const { records, byId } = M.prepare(payload());

    it('puts module content first by default, then disease nodes by name', () => {
        assert.deepEqual(M.sortRecords(records, 'curated').map((r) => r.label), [
            'Conserved Fibrotic Response Module',
            'Mesenchymal Cell Activation',
            'Matrix Deposition',
            'Airway Remodeling',
            'Dermal Fibroblast Activation',
            'Dermal Fibroblast Activation',
            'Hepatic Stellate Cell Activation',
            'Straße Signalling',
        ]);
    });

    it('ranks an exact name far above a partial one', () => {
        const exact = M.documentBoost(byId.get('d:Asthma#Airway Remodeling'), 'airway remodeling');
        const partial = M.documentBoost(byId.get('fibrotic_response'), 'fibrotic');
        assert.ok(exact > partial * 2);
    });

    it('ranks a module node above a disease node of the same name', () => {
        const disease = byId.get('d:Asthma#Airway Remodeling');
        const boost = M.documentBoost(disease, 'zzz');
        assert.ok(M.documentBoost(byId.get(NODE), 'zzz') > boost);
    });

    it('ranks a module node with no disease below one with diseases', () => {
        const used = M.documentBoost(byId.get(NODE), 'zzz');
        const unused = M.documentBoost(byId.get('fibrotic_response#Matrix Deposition'), 'zzz');
        assert.ok(used > unused);
    });
});

describe('the disease list under a module node', () => {
    const { byId, data } = M.prepare(payload());

    it('groups nodes by disease, alphabetically', () => {
        const groups = M.groupInstances(byId.get(NODE), data);
        assert.deepEqual(groups.map((g) => g.name), ['Liver Cirrhosis', 'Systemic Sclerosis']);
        assert.equal(groups[1].nodes.length, 2);
        assert.equal(groups[1].nodes[1].anchor, 'strasse-signalling');
    });

    it('says which module node placed a disease under a module', () => {
        const groups = M.groupInstances(byId.get('fibrotic_response'), data);
        assert.equal(groups[0].nodes[0].via, 'Mesenchymal Cell Activation');
    });
});

describe('search text', () => {
    const { byId, data } = M.prepare(payload());

    it('indexes the names of the disease nodes filed under a module node', () => {
        const doc = M.toDocument(byId.get(NODE), data);
        assert.match(doc.node_names, /Hepatic Stellate Cell Activation/);
    });

    it('indexes a disease node with its disease and the module node it conforms to', () => {
        const doc = M.toDocument(byId.get('d:Liver_Cirrhosis#Hepatic Stellate Cell Activation'), data);
        assert.equal(doc.label, 'Hepatic Stellate Cell Activation');
        assert.equal(doc.disease, 'Liver Cirrhosis');
        assert.match(doc.module_name, /Mesenchymal Cell Activation/);
        assert.match(doc.description, /myofibroblasts/);
    });

    it('finds the node names that explain a match', () => {
        assert.deepEqual(M.matchingNodeNames(byId.get(NODE), data, ['stellate'], 3),
            ['Hepatic Stellate Cell Activation']);
    });
});

describe('the models under a result', () => {
    const { byId, data } = M.prepare(payload());

    it('lists a disease node\'s own models, animal before in vitro', () => {
        const record = byId.get('d:Liver_Cirrhosis#Hepatic Stellate Cell Activation');
        assert.equal(record.modelCount, 2);
        assert.equal(record.hasModels, M.HAS_MODELS);
        const groups = M.groupModels(record, data);
        assert.deepEqual(groups.map((g) => g.label), ['Animal', 'In vitro']);
        assert.equal(groups[0].models[0].name, 'CCl4 mouse');
        assert.equal(groups[0].models[0].anchor, 'animal-model-ccl4-mouse');
        assert.equal(groups[0].models[0].nodes[0].relationship, 'Recapitulates');
        assert.equal(groups[1].models[0].nodes[0].relationship, 'Partially recapitulates');
    });

    it('gives a module node its own models and those of the disease nodes linked to it', () => {
        const record = byId.get(NODE);
        assert.equal(record.modelCount, 4);
        const groups = M.groupModels(record, data);
        assert.deepEqual(groups.map((g) => [g.label, g.models.length]), [['Animal', 1], ['In vitro', 2], ['Computational', 1]]);
        // The module's own model comes first and links to the module page.
        const own = groups[1].models[0];
        assert.equal(own.name, 'Scar-in-a-Jar assay');
        assert.equal(own.inModule, true);
        assert.equal(own.slug, 'fibrotic_response');
        assert.equal(own.anchor, 'experimental-model-scar-in-a-jar-assay');
        assert.equal(groups[1].models[1].where, 'Liver Cirrhosis');
        // One model linked to two disease nodes is one entry naming both.
        assert.deepEqual(groups[2].models[0].nodes.map((n) => n.name),
            ['Dermal Fibroblast Activation', 'Straße Signalling']);
    });

    it('gives a module the models of its nodes, saying which node', () => {
        const record = byId.get('fibrotic_response');
        assert.equal(record.modelCount, 4);
        assert.equal(M.groupModels(record, data)[0].models[0].nodes[0].via, 'Mesenchymal Cell Activation');
    });

    it('marks a record with no models', () => {
        const record = byId.get('d:Asthma#Airway Remodeling');
        assert.equal(record.hasModels, M.NO_MODELS);
        assert.deepEqual(M.groupModels(record, data), []);
    });
});
