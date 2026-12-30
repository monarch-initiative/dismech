/* Pathograph "Group by" (#14539): collapse sets of nodes into super-nodes.

   Collapsing happens here, in the client, on a copy of the payload. graph.py's
   output is never changed, so every member node and its evidence stays one
   expand away, and the exports (CX2, KGX) are unaffected.

   This file is plain JavaScript with no Jinja syntax, so the page inlines it
   with an include and tests/test_pathograph_grouping.py loads it under node. */
var PathographGrouping = (function() {
    /* Modes can be combined. They run in this order, each on the graph the
       previous one left, so the treatment pass sees grouped phenotypes and
       modules as single targets, and chains are found last among whatever
       nodes no other mode took. */
    var MODES = [
        {key: "none", label: "None"},
        {key: "phenotype_system", label: "Phenotype system"},
        {key: "module", label: "Mechanism module"},
        {key: "treatment_target", label: "Treatment target"},
        {key: "chain", label: "Linear chains"}
    ];

    /* Predicates that explain a phenotype (qc_plugins.CAUSAL_PREDICATES). A
       phenotype reached only by a treatment or readout edge is not explained. */
    var CAUSAL_PREDICATES = {causes: true, leads_to: true, triggers: true, exacerbates: true};

    /* A group needs at least two members, and grouping stops before the graph
       shrinks below MIN_VISIBLE_NODES nodes or MIN_KEPT_FRACTION of its nodes,
       so the main chains stay readable rather than folding into two boxes. The
       mechanism backbone (pathophysiology nodes) is held to the same floor. */
    var MIN_GROUP_SIZE = 2;
    var MIN_VISIBLE_NODES = 3;
    var MIN_KEPT_FRACTION = 1 / 3;
    var GROUP_ID_PREFIX = "__group__:";

    function modeLabel(mode) {
        for (var i = 0; i < MODES.length; i++) {
            if (MODES[i].key === mode) return MODES[i].label;
        }
        return mode;
    }

    /* Orphan targets signal a curation error, so they are never swallowed.
       A box from an earlier pass is not regrouped either. */
    function isGroupable(node) {
        return !!node && !node.is_group && !node.is_orphan && node.node_type !== "orphan" && node.node_type !== "unknown";
    }

    function groupKeys(node) {
        return (node && node.group_keys) || {};
    }

    function humanizeModule(stem) {
        var text = String(stem).replace(/_/g, " ");
        return text.charAt(0).toUpperCase() + text.slice(1);
    }

    function neighbourSets(data) {
        var preds = {}, succs = {};
        data.nodes.forEach(function(n) { preds[n.id] = {}; succs[n.id] = {}; });
        data.edges.forEach(function(e) {
            if (succs[e.source]) succs[e.source][e.target] = true;
            if (preds[e.target]) preds[e.target][e.source] = true;
        });
        return {preds: preds, succs: succs};
    }

    function explainedPhenotypes(data) {
        var explained = {};
        data.edges.forEach(function(e) {
            /* A self-loop explains nothing, as in qc_plugins.causal_inlink_coverage. */
            if (CAUSAL_PREDICATES[e.predicate] && e.source !== e.target) explained[e.target] = true;
        });
        return explained;
    }

    function bucket(nodes, keyFn) {
        var buckets = {}, order = [];
        nodes.forEach(function(n) {
            var key = keyFn(n);
            if (!key) return;
            if (!buckets[key]) { buckets[key] = []; order.push(key); }
            buckets[key].push(n.id);
        });
        return order.map(function(key) { return {key: key, members: buckets[key]}; });
    }

    function phenotypeSystemGroups(data) {
        var phenotypes = data.nodes.filter(function(n) {
            return n.node_type === "phenotype" && isGroupable(n);
        });
        return bucket(phenotypes, function(n) { return groupKeys(n).phenotype_system; })
            .map(function(g) {
                return {key: g.key, label: g.key + " phenotypes", members: g.members};
            });
    }

    function treatmentTargetGroups(data) {
        var nb = neighbourSets(data);
        var byId = {};
        data.nodes.forEach(function(n) { byId[n.id] = n; });
        var treatments = data.nodes.filter(function(n) {
            return n.node_type === "treatment" && isGroupable(n);
        });
        return bucket(treatments, function(n) {
            var targets = Object.keys(nb.succs[n.id] || {}).sort();
            return targets.length ? JSON.stringify(targets) : null;
        }).map(function(g) {
            /* A target may be a box from an earlier pass; name it by its label. */
            var targets = JSON.parse(g.key).map(function(id) {
                return byId[id] && byId[id].is_group ? byId[id].label : id;
            });
            var shown = targets.length > 2 ? targets.slice(0, 2).join(", ") + ", …" : targets.join(", ");
            return {key: g.key, label: "Treatments → " + shown, members: g.members};
        });
    }

    function moduleGroups(data) {
        var mechanisms = data.nodes.filter(function(n) {
            return n.node_type === "pathophysiology" && isGroupable(n);
        });
        return bucket(mechanisms, function(n) {
            var modules = groupKeys(n).modules;
            return modules && modules.length ? modules[0] : null;
        }).map(function(g) {
            return {key: g.key, label: humanizeModule(g.key) + " module", members: g.members};
        });
    }

    /* Maximal runs of nodes with exactly one predecessor and one successor,
       followed predecessor to successor. Branch points and the chain's ends stay
       visible, so the collapsed run reads "A -> ... -> D (n steps)" in place. */
    function chainGroups(data) {
        var nb = neighbourSets(data);
        var byId = {};
        data.nodes.forEach(function(n) { byId[n.id] = n; });
        function single(map) {
            var keys = Object.keys(map);
            return keys.length === 1 ? keys[0] : null;
        }
        function linear(id) {
            var n = byId[id];
            if (!isGroupable(n)) return false;
            var p = single(nb.preds[id]), s = single(nb.succs[id]);
            return !!p && !!s && p !== id && s !== id;
        }
        var used = {}, groups = [];
        data.nodes.forEach(function(n) {
            if (used[n.id] || !linear(n.id)) return;
            /* Walk back to the start of the run; stop on a cycle. */
            var start = n.id, seen = {};
            seen[start] = true;
            while (true) {
                var p = single(nb.preds[start]);
                if (!linear(p) || seen[p] || used[p]) break;
                seen[p] = true;
                start = p;
            }
            var run = [], cur = start, inRun = {};
            while (cur && linear(cur) && !inRun[cur] && !used[cur]) {
                run.push(cur);
                inRun[cur] = true;
                cur = single(nb.succs[cur]);
            }
            run.forEach(function(id) { used[id] = true; });
            if (run.length >= MIN_GROUP_SIZE) {
                groups.push({
                    key: run[0],
                    label: run[0] + " → … → " + run[run.length - 1] + " (" + run.length + " steps)",
                    members: run
                });
            }
        });
        return groups;
    }

    function candidateGroups(data, mode) {
        var groups;
        if (mode === "phenotype_system") groups = phenotypeSystemGroups(data);
        else if (mode === "treatment_target") groups = treatmentTargetGroups(data);
        else if (mode === "module") groups = moduleGroups(data);
        else if (mode === "chain") groups = chainGroups(data);
        else groups = [];
        groups = groups.filter(function(g) { return g.members.length >= MIN_GROUP_SIZE; });
        groups.forEach(function(g) { g.id = GROUP_ID_PREFIX + mode + ":" + g.key; });
        /* Largest first, so the floor below spends its budget on the biggest wins. */
        groups.sort(function(a, b) {
            return b.members.length - a.members.length || (a.label < b.label ? -1 : a.label > b.label ? 1 : 0);
        });
        return groups;
    }

    function edgeStyleKey(e) {
        return [
            e.predicate || "",
            e.is_orphan ? "orphan" : "",
            (e.hypothesis_groups || []).slice().sort().join(",")
        ].join("|");
    }

    /* Selected modes in the fixed order they run in (MODES order). "none" and
       unknown keys are dropped, so [] means grouping is off. */
    function normalizeModes(modes) {
        if (!modes) return [];
        if (!Array.isArray(modes)) modes = [modes];
        var wanted = {};
        modes.forEach(function(m) { wanted[m] = true; });
        return MODES.map(function(m) { return m.key; }).filter(function(k) {
            return k !== "none" && wanted[k];
        });
    }

    /* One pass: collapse `mode`'s groups in `graph`, the output of the
       previous pass. A pass only groups original nodes, never an earlier
       pass's box, but it sees the earlier boxes as neighbours, so treatments
       aimed at different phenotypes of one system share a target once the
       phenotypes are grouped. */
    function groupingPass(graph, mode, ctx) {
        var byId = {};
        graph.nodes.forEach(function(n) { byId[n.id] = n; });
        var applied = [];
        candidateGroups(graph, mode).forEach(function(g) {
            if (ctx.expanded[g.id]) { ctx.expandedGroups.push(g); return; }
            var saved = g.members.length - 1;
            var mechanismMembers = g.members.filter(function(id) { return byId[id].node_type === "pathophysiology"; }).length;
            var mechanismSaved = mechanismMembers ? mechanismMembers - 1 : 0;
            if (ctx.visible - saved < ctx.floor || ctx.visibleMechanisms - mechanismSaved < ctx.mechanismFloor) {
                ctx.skipped.push(g);
                return;
            }
            ctx.visible -= saved;
            ctx.visibleMechanisms -= mechanismSaved;
            applied.push(g);
        });
        if (!applied.length) return graph;

        var repOf = {};
        var groupNodes = applied.map(function(g) {
            var members = g.members.map(function(id) { return byId[id]; });
            var types = {};
            members.forEach(function(m) { types[m.node_type] = true; repOf[m.id] = g.id; });
            var first = members[0];
            var unexplained = members.filter(function(m) {
                return m.node_type === "phenotype" && !ctx.explained[m.id];
            }).map(function(m) { return m.id; });
            return {
                id: g.id,
                label: g.label,
                node_type: Object.keys(types).length === 1 ? first.node_type : "pathophysiology",
                color: first.color,
                is_orphan: false,
                is_group: true,
                group_mode: mode,
                members: members,
                unexplained: unexplained,
                internal_edges: 0
            };
        });
        var groupById = {};
        groupNodes.forEach(function(g) { groupById[g.id] = g; });

        var nodes = graph.nodes.filter(function(n) { return !repOf[n.id]; }).concat(groupNodes);
        var edges = [], merged = {};
        graph.edges.forEach(function(e) {
            var s = repOf[e.source] || e.source, t = repOf[e.target] || e.target;
            var count = e.multiplicity || 1;
            if (s === t && groupById[s]) { groupById[s].internal_edges += count; return; }
            if (s === e.source && t === e.target) { edges.push(e); return; }
            var key = s + "\u0000" + t + "\u0000" + edgeStyleKey(e);
            var m = merged[key];
            if (!m) {
                m = {};
                for (var k in e) { if (Object.prototype.hasOwnProperty.call(e, k)) m[k] = e[k]; }
                m.source = s;
                m.target = t;
                m.multiplicity = 0;
                m.merged = [];
                merged[key] = m;
                edges.push(m);
            }
            /* An edge merged in an earlier pass carries its originals along, so
               the count and hover list always refer to graph.py's edges. */
            m.multiplicity += count;
            m.merged = m.merged.concat(e.merged || [e]);
        });
        ctx.groups = ctx.groups.concat(groupNodes);
        return {nodes: nodes, edges: edges};
    }

    /* Build the drawn graph for a set of modes. `expanded` holds the ids of
       groups the reader has opened. The floor below is shared by every pass,
       so stacking modes can never fold a graph further than one mode could. */
    function applyGrouping(data, modes, expanded) {
        modes = normalizeModes(modes);
        var total = data.nodes.length;
        var mechanismTotal = data.nodes.filter(function(n) { return n.node_type === "pathophysiology"; }).length;
        var ctx = {
            expanded: expanded || {},
            explained: explainedPhenotypes(data),
            floor: Math.max(MIN_VISIBLE_NODES, Math.ceil(total * MIN_KEPT_FRACTION)),
            mechanismFloor: Math.min(mechanismTotal, Math.max(MIN_VISIBLE_NODES, Math.ceil(mechanismTotal * MIN_KEPT_FRACTION))),
            visible: total,
            visibleMechanisms: mechanismTotal,
            groups: [],
            skipped: [],
            expandedGroups: []
        };
        var graph = {nodes: data.nodes, edges: data.edges};
        modes.forEach(function(mode) { graph = groupingPass(graph, mode, ctx); });
        return {
            modes: modes,
            nodes: graph.nodes,
            edges: graph.edges,
            groups: ctx.groups,
            skipped: ctx.skipped,
            expanded: ctx.expandedGroups
        };
    }

    /* Drawn-edge count is the complexity the reader sees; node count breaks ties. */
    function complexity(view) {
        return view.edges.length * 10000 + view.nodes.length;
    }

    /* Every non-empty combination of the grouping modes, fewest modes first. */
    function modeCombinations() {
        var keys = MODES.map(function(m) { return m.key; }).filter(function(k) { return k !== "none"; });
        var combos = [];
        for (var mask = 1; mask < (1 << keys.length); mask++) {
            combos.push(keys.filter(function(k, i) { return mask & (1 << i); }));
        }
        combos.sort(function(a, b) { return a.length - b.length; });
        return combos;
    }

    /* Which modes to show first. Off unless the graph has more edges than the
       knowledge-base mean; then the combination that draws the fewest edges.
       A mode that changes nothing is never added, because combinations are
       tried smallest first and only a strictly better score replaces the best. */
    function chooseDefaultModes(data, meanEdgeCount) {
        if (meanEdgeCount == null || !(data.edges.length > meanEdgeCount)) return [];
        var best = [], bestScore = complexity(data);
        modeCombinations().forEach(function(combo) {
            var view = applyGrouping(data, combo, {});
            if (!view.groups.length) return;
            var score = complexity(view);
            if (score < bestScore) { best = combo; bestScore = score; }
        });
        return best;
    }

    /* A mode is worth offering if it groups something on its own, or as part
       of the full combination (treatments that only share a target once their
       phenotypes are grouped). */
    function availableModes(data) {
        var all = applyGrouping(data, modeCombinations().pop(), {});
        var available = {};
        all.groups.forEach(function(g) { available[g.group_mode] = true; });
        MODES.forEach(function(m) {
            if (m.key !== "none" && candidateGroups(data, m.key).length) available[m.key] = true;
        });
        return available;
    }

    return {
        MODES: MODES,
        CAUSAL_PREDICATES: CAUSAL_PREDICATES,
        MIN_VISIBLE_NODES: MIN_VISIBLE_NODES,
        modeLabel: modeLabel,
        normalizeModes: normalizeModes,
        candidateGroups: candidateGroups,
        applyGrouping: applyGrouping,
        chooseDefaultModes: chooseDefaultModes,
        availableModes: availableModes
    };
})();

if (typeof module !== "undefined" && module.exports) module.exports = PathographGrouping;

/* Pathograph: interactive D3.js causal mechanism network */
var NODE_SHAPES = {
    pathophysiology: "roundrect",
    phenotype: "ellipse",
    environmental: "diamond",
    genetic: "hexagon",
    treatment: "rect",
    biochemical: "circle",
    experimental_model: "roundrect",
    animal_model: "roundrect",
    computational_model: "roundrect",
    orphan: "roundrect",
    unknown: "roundrect"
};
var NODE_TYPE_LABELS = {
    pathophysiology: "Pathophysiology",
    phenotype: "Phenotype",
    environmental: "Environmental",
    genetic: "Genetics / Variants",
    treatment: "Medical Actions",
    biochemical: "Biochemical",
    experimental_model: "Experimental Models / Non-animal Systems",
    animal_model: "Animal Models",
    computational_model: "Computational Models",
    orphan: "Uncategorized"
};
var NODE_STROKE = {
    pathophysiology: "#93c5fd",
    phenotype: "#fcd34d",
    environmental: "#86efac",
    genetic: "#c4b5fd",
    treatment: "#f9a8d4",
    biochemical: "#a5b4fc",
    experimental_model: "#14b8a6",
    animal_model: "#8b5cf6",
    computational_model: "#65a30d",
    orphan: "#dc2626"
};
var NODE_TYPE_ICONS = {
    pathophysiology: "⚙",
    phenotype: "◉",
    environmental: "◇",
    genetic: "🧬",
    treatment: "💊",
    biochemical: "⚗",
    experimental_model: "🧫",
    animal_model: "🐁",
    computational_model: "🧮",
    orphan: "?"
};
var EXPERIMENTAL_MODEL_TYPE_ICONS = {
    CELL_LINE: "🧫",
    PRIMARY_CELL_CULTURE: "🧫",
    IPSC_DERIVED_MODEL: "🧫",
    ORGANOID: "◍",
    ORGAN_ON_CHIP: "▣",
    CO_CULTURE: "⇄"
};

function humanizeEnum(value) {
    return value ? String(value).replace(/_/g, " ") : "";
}

function getModelTypeIcon(modelType) {
    return EXPERIMENTAL_MODEL_TYPE_ICONS[modelType] || NODE_TYPE_ICONS.experimental_model;
}

function getNodeIcon(nodeData) {
    if (nodeData && nodeData.node_type === "experimental_model") {
        var modelType = nodeData.meta && nodeData.meta.model_type;
        return getModelTypeIcon(modelType);
    }
    if (nodeData && nodeData.node_type === "computational_model") {
        return NODE_TYPE_ICONS.computational_model;
    }
    return NODE_TYPE_ICONS[(nodeData || {}).node_type] || "";
}

function isReadoutEdge(edgeData) {
    return edgeData && edgeData.predicate === "readout";
}

function hasHypothesisGroups(edgeData) {
    return edgeData && edgeData.hypothesis_groups && edgeData.hypothesis_groups.length;
}

/* A protective exposure must not read as a causal arrow, so it gets its
   own green dashed style instead of the default causal grey. */
function isProtectiveEdge(edgeData) {
    return edgeData && edgeData.predicate === "protects_against";
}

/* Model-link edge styling, keyed by predicate so it stays in step with
   EDGE_STYLE_BY_PREDICATE in cx2_export.py. Claims that are not causal --
   a falsified model, a pure readout, a rescue -- must not end in a causal
   arrowhead, for the same reason a protective exposure does not. */
var MODEL_EDGE_STYLES = {
    models:           {stroke: "#0f766e", dash: "none", marker: "pg-arrow"},
    partially_models: {stroke: "#0f766e", dash: "2 3",  marker: "pg-arrow"},
    perturbs:         {stroke: "#0f766e", dash: "5 3",  marker: "pg-arrow"},
    measures:         {stroke: "#0f766e", dash: "2 3",  marker: "pg-arrow-model-readout"},
    rescues:          {stroke: "#0f766e", dash: "5 3",  marker: "pg-arrow-model-tee"},
    fails_to_model:   {stroke: "#b91c1c", dash: "2 3",  marker: "pg-arrow-failed-model"}
};

/* Treatment links curated as not working or as harmful (#10151). Same
   styles as EDGE_STYLE_BY_PREDICATE in cx2_export.py. */
var NEGATIVE_TREATMENT_EDGE_STYLES = {
    no_effect_on: {stroke: "#b91c1c", dash: "2 3", marker: "pg-arrow-failed-model"},
    worsens:      {stroke: "#b45309", dash: "5 3", marker: "pg-arrow-worsens"}
};

function predicateEdgeStyle(edgeData) {
    if (!edgeData) return null;
    return MODEL_EDGE_STYLES[edgeData.predicate]
        || NEGATIVE_TREATMENT_EDGE_STYLES[edgeData.predicate] || null;
}

function edgeStroke(edgeData) {
    if (edgeData.is_orphan) return "#dc2626";
    var edgeStyle = predicateEdgeStyle(edgeData);
    if (edgeStyle) return edgeStyle.stroke;
    if (isReadoutEdge(edgeData)) return "#4f46e5";
    if (isProtectiveEdge(edgeData)) return "#059669";
    if (hasHypothesisGroups(edgeData)) return "#7c3aed";
    return "#9ca3af";
}

function edgeDashArray(edgeData) {
    if (edgeData.is_orphan) return "6 4";
    var styleDash = predicateEdgeStyle(edgeData);
    if (styleDash) return styleDash.dash;
    if (isReadoutEdge(edgeData)) return "3 4";
    if (isProtectiveEdge(edgeData)) return "5 3";
    return "none";
}

function edgeMarker(edgeData) {
    if (edgeData.is_orphan) return "url(#pg-arrow-orphan)";
    var styleMarker = predicateEdgeStyle(edgeData);
    if (styleMarker) return "url(#" + styleMarker.marker + ")";
    if (isReadoutEdge(edgeData)) return "url(#pg-arrow-readout)";
    if (isProtectiveEdge(edgeData)) return "url(#pg-arrow-protective)";
    if (hasHypothesisGroups(edgeData)) return "url(#pg-arrow-hypothesis)";
    return "url(#pg-arrow)";
}

function edgeTitle(edgeData) {
    var parts = [edgeData.source + " -> " + edgeData.target];
    if (edgeData.predicate) parts.push(humanizeEnum(edgeData.predicate));
    if (edgeData.hypothesis_groups && edgeData.hypothesis_groups.length) parts.push("hypotheses: " + edgeData.hypothesis_groups.join(", "));
    if (edgeData.causal_link_type) parts.push("causal link: " + humanizeEnum(edgeData.causal_link_type));
    if (edgeData.relationship) parts.push(humanizeEnum(edgeData.relationship));
    if (edgeData.direction) parts.push("direction: " + humanizeEnum(edgeData.direction));
    if (edgeData.endpoint_context) parts.push("context: " + humanizeEnum(edgeData.endpoint_context));
    if (edgeData.intermediate_mechanisms && edgeData.intermediate_mechanisms.length) parts.push("intermediates: " + edgeData.intermediate_mechanisms.join("; "));
    if (edgeData.description) parts.push(edgeData.description);
    return parts.join("\n");
}

/* -- Jump from a pathograph node to the matching card on the page -- */
/* A card advertises its section in the singular ("phenotype"), while a
   normalised entity reference carries the schema slot ("phenotypes#Name").
   Canonicalise both sides before comparing, or the section-preference step
   below never fires for a normalised ref and silently degrades to matching
   on name alone — which picks the wrong card when the same name appears in
   two sections. Map comes from SECTION_KEYS so it cannot drift (#9394). */
var KIND_ALIASES = {"animal_model": "animal_models", "computational_model": "computational_models", "dataset": "datasets", "discussion": "discussions", "experimental_model": "experimental_models", "mechanistic_hypothesis": "mechanistic_hypotheses", "phenotype": "phenotypes", "stage": "stages", "subtype": "has_subtypes", "treatment": "treatments", "variant": "variants"};
function canonicalKind(kind) {
    if (!kind) return kind;
    return Object.prototype.hasOwnProperty.call(KIND_ALIASES, kind)
        ? KIND_ALIASES[kind]
        : kind;
}

function findCardForNode(nodeId, nodeType) {
    var candidates = document.querySelectorAll("[data-dismech-node]");
    var fallback = null;
    for (var i = 0; i < candidates.length; i++) {
        var el = candidates[i];
        if (el.getAttribute("data-dismech-node") !== nodeId) continue;
        /* Prefer the card whose section matches the node type, since the same
           name can appear in more than one section. */
        if (!nodeType || canonicalKind(el.getAttribute("data-dismech-type")) === canonicalKind(nodeType)) return el;
        if (!fallback) fallback = el;
    }
    if (fallback) return fallback;
    /* Dangling semantic refs arrive as "section#Name" and are drawn as orphan
       nodes, but the card they name is usually right there on the page. */
    var hash = nodeId.indexOf("#");
    if (hash > 0) {
        return findCardForNode(nodeId.slice(hash + 1), nodeId.slice(0, hash));
    }
    return null;
}

function jumpToCard(nodeId, nodeType) {
    var target = findCardForNode(nodeId, nodeType);
    if (!target) return false;
    /* Expand any collapsed <details> ancestors, e.g. phenotype category groups. */
    var ancestor = target.parentElement;
    while (ancestor) {
        if (ancestor.tagName === "DETAILS") ancestor.open = true;
        ancestor = ancestor.parentElement;
    }
    target.scrollIntoView({behavior: "smooth", block: "start"});
    target.classList.remove("dismech-jump-flash");
    void target.offsetWidth; /* restart the animation on a repeat jump */
    target.classList.add("dismech-jump-flash");
    window.setTimeout(function() {
        target.classList.remove("dismech-jump-flash");
    }, 2500);
    return true;
}

function renderPathograph(containerId, data) {
    var container = document.getElementById(containerId);
    var svgEl = document.getElementById(containerId + "-svg");
    var tooltipEl = document.getElementById(containerId + "-tooltip");
    var legendEl = document.getElementById(containerId + "-legend");
    var groupbarEl = document.getElementById(containerId + "-groupbar");
    if (!data || !data.nodes || !data.nodes.length) return;

    /* Node id of the tooltip the user clicked (pinned), if any. */
    var pinnedNodeId = null;

    var nodeMap = {};
    data.nodes.forEach(function(n) { nodeMap[n.id] = n; });

    /* -- Group by (#14539) --
       Collapsing is done client-side by PathographGrouping on a copy of the
       payload. A graph with more edges than the knowledge-base mean opens
       in whichever combination of modes draws the fewest edges. */
    var grouping = data.grouping || {};
    var defaultGroupModes = PathographGrouping.chooseDefaultModes(data, grouping.mean_edge_count);
    var groupModes = defaultGroupModes.slice();
    var expandedGroups = {};
    var view = null;

    /* -- SVG setup with zoom -- */
    var svg = d3.select(svgEl).attr("preserveAspectRatio", "xMidYMid meet");
    var rootG = svg.append("g").attr("class", "pathograph-root");

    var zoom = d3.zoom()
        .scaleExtent([0.3, 3])
        .on("zoom", function(event) {
            rootG.attr("transform", event.transform);
        });
    svg.call(zoom);

    /* -- Arrow marker -- */
    svg.append("defs").append("marker")
        .attr("id", "pg-arrow")
        .attr("viewBox", "0 0 10 6")
        .attr("refX", 10).attr("refY", 3)
        .attr("markerWidth", 8).attr("markerHeight", 6)
        .attr("orient", "auto")
        .append("path")
        .attr("d", "M0,0 L10,3 L0,6 Z")
        .attr("fill", "#9ca3af");

    svg.select("defs").append("marker")
        .attr("id", "pg-arrow-orphan")
        .attr("viewBox", "0 0 10 6")
        .attr("refX", 10).attr("refY", 3)
        .attr("markerWidth", 8).attr("markerHeight", 6)
        .attr("orient", "auto")
        .append("path")
        .attr("d", "M0,0 L10,3 L0,6 Z")
        .attr("fill", "#dc2626");

    svg.select("defs").append("marker")
        .attr("id", "pg-arrow-readout")
        .attr("viewBox", "0 0 10 6")
        .attr("refX", 10).attr("refY", 3)
        .attr("markerWidth", 8).attr("markerHeight", 6)
        .attr("orient", "auto")
        .append("path")
        .attr("d", "M0,0 L10,3 L0,6 Z")
        .attr("fill", "#4f46e5");

    /* Tee head, not a triangle: a protective exposure is an inhibition, and
       this matches the tee CX2 already uses for treatment INHIBITS. */
    svg.select("defs").append("marker")
        .attr("id", "pg-arrow-protective")
        .attr("viewBox", "0 0 10 6")
        .attr("refX", 10).attr("refY", 3)
        .attr("markerWidth", 8).attr("markerHeight", 6)
        .attr("orient", "auto")
        .append("path")
        .attr("d", "M8,0 L10,0 L10,6 L8,6 Z")
        .attr("fill", "#059669");

    svg.select("defs").append("marker")
        .attr("id", "pg-arrow-failed-model")
        .attr("viewBox", "0 0 10 6")
        .attr("refX", 10).attr("refY", 3)
        .attr("markerWidth", 8).attr("markerHeight", 6)
        .attr("orient", "auto")
        .append("path")
        .attr("d", "M8,0 L10,0 L10,6 L8,6 Z")
        .attr("fill", "#b91c1c");

    svg.select("defs").append("marker")
        .attr("id", "pg-arrow-worsens")
        .attr("viewBox", "0 0 10 6")
        .attr("refX", 10).attr("refY", 3)
        .attr("markerWidth", 8).attr("markerHeight", 6)
        .attr("orient", "auto")
        .append("path")
        .attr("d", "M0,0 L10,3 L0,6 Z")
        .attr("fill", "#b45309");

    svg.select("defs").append("marker")
        .attr("id", "pg-arrow-model-tee")
        .attr("viewBox", "0 0 10 6")
        .attr("refX", 10).attr("refY", 3)
        .attr("markerWidth", 8).attr("markerHeight", 6)
        .attr("orient", "auto")
        .append("path")
        .attr("d", "M8,0 L10,0 L10,6 L8,6 Z")
        .attr("fill", "#0f766e");

    svg.select("defs").append("marker")
        .attr("id", "pg-arrow-model-readout")
        .attr("viewBox", "0 0 10 6")
        .attr("refX", 9).attr("refY", 3)
        .attr("markerWidth", 8).attr("markerHeight", 6)
        .attr("orient", "auto")
        .append("circle")
        .attr("cx", 6).attr("cy", 3).attr("r", 2.5)
        .attr("fill", "#0f766e");

    svg.select("defs").append("marker")
        .attr("id", "pg-arrow-hypothesis")
        .attr("viewBox", "0 0 10 6")
        .attr("refX", 10).attr("refY", 3)
        .attr("markerWidth", 8).attr("markerHeight", 6)
        .attr("orient", "auto")
        .append("path")
        .attr("d", "M0,0 L10,3 L0,6 Z")
        .attr("fill", "#7c3aed");

    var edgesG = rootG.append("g").attr("class", "pg-edges");
    var nodesG = rootG.append("g").attr("class", "pg-nodes");

    /* -- Shape helpers -- */
    function drawNodeShape(sel, nodeData, w, h) {
        var shape = NODE_SHAPES[nodeData.node_type] || "roundrect";
        var stroke = NODE_STROKE[nodeData.node_type] || "#d1d5db";
        var strokeDash = nodeData.is_orphan ? "6 4" : "none";
        if (nodeData.is_orphan) stroke = "#dc2626";

        if (shape === "ellipse") {
            sel.append("ellipse")
                .attr("rx", w/2).attr("ry", h/2)
                .attr("fill", nodeData.color).attr("stroke", stroke).attr("stroke-width", 1.5)
                .attr("stroke-dasharray", strokeDash);
        } else if (shape === "diamond") {
            var dx = w/2, dy = h/2;
            sel.append("polygon")
                .attr("points", "0,"+(-dy)+" "+(dx)+",0 0,"+(dy)+" "+(-dx)+",0")
                .attr("fill", nodeData.color).attr("stroke", stroke).attr("stroke-width", 1.5)
                .attr("stroke-dasharray", strokeDash);
        } else if (shape === "hexagon") {
            var hx = w/2, hy = h/2, inset = w*0.2;
            sel.append("polygon")
                .attr("points",
                    (-hx+inset)+","+(-hy)+" "+(hx-inset)+","+(-hy)+" "+
                    (hx)+",0 "+(hx-inset)+","+(hy)+" "+
                    (-hx+inset)+","+(hy)+" "+(-hx)+",0")
                .attr("fill", nodeData.color).attr("stroke", stroke).attr("stroke-width", 1.5)
                .attr("stroke-dasharray", strokeDash);
        } else if (shape === "circle") {
            var r = Math.min(w, h) / 2;
            sel.append("circle")
                .attr("r", r)
                .attr("fill", nodeData.color).attr("stroke", stroke).attr("stroke-width", 1.5)
                .attr("stroke-dasharray", strokeDash);
        } else if (shape === "rect") {
            sel.append("rect")
                .attr("x", -w/2).attr("y", -h/2).attr("width", w).attr("height", h)
                .attr("fill", nodeData.color).attr("stroke", stroke).attr("stroke-width", 1.5)
                .attr("stroke-dasharray", strokeDash);
        } else {
            /* roundrect (default) */
            sel.append("rect")
                .attr("x", -w/2).attr("y", -h/2).attr("width", w).attr("height", h)
                .attr("rx", 8).attr("ry", 8)
                .attr("fill", nodeData.color).attr("stroke", stroke).attr("stroke-width", 1.5)
                .attr("stroke-dasharray", strokeDash);
        }
    }

    function nodeLabel(n) {
        return n.is_group ? n.label : n.id;
    }

    function mergedEdgeTitle(e) {
        var parts = [e.multiplicity + " edges merged"];
        if (e.predicate) parts.push(humanizeEnum(e.predicate));
        if (e.hypothesis_groups && e.hypothesis_groups.length) parts.push("hypotheses: " + e.hypothesis_groups.join(", "));
        e.merged.slice(0, 8).forEach(function(m) { parts.push(m.source + " -> " + m.target); });
        if (e.merged.length > 8) parts.push("... and " + (e.merged.length - 8) + " more");
        return parts.join("\n");
    }

    /* -- Layout and draw the current view; re-run on every grouping change -- */
    function layoutAndDraw() {
        view = PathographGrouping.applyGrouping(data, groupModes, expandedGroups);
        view.groups.forEach(function(gn) { nodeMap[gn.id] = gn; });

        var g = new dagre.graphlib.Graph({ multigraph: true });
        g.setGraph({ rankdir: "LR", nodesep: 40, ranksep: 80, marginx: 30, marginy: 30 });
        g.setDefaultEdgeLabel(function() { return {}; });
        view.nodes.forEach(function(n) {
            var labelLen = nodeLabel(n).length;
            var w = n.is_group
                ? Math.max(160, Math.min(260, labelLen * 7 + 40))
                : Math.max(120, Math.min(220, labelLen * 8 + 30));
            g.setNode(n.id, { width: w, height: n.is_group ? 56 : 44, label: nodeLabel(n) });
        });
        view.edges.forEach(function(e, edgeIndex) {
            // Different roles may connect the same variant and gene.
            g.setEdge(e.source, e.target, {}, String(edgeIndex));
        });
        dagre.layout(g);

        var graphInfo = g.graph();
        var totalW = graphInfo.width + 60;
        var totalH = graphInfo.height + 60;
        svg.attr("viewBox", "0 0 " + totalW + " " + totalH)
            .style("min-height", Math.min(totalH, 600) + "px");
        svg.call(zoom.transform, d3.zoomIdentity);

        edgesG.selectAll("*").remove();
        nodesG.selectAll("*").remove();

        /* -- Draw edges -- */
        view.edges.forEach(function(e, edgeIndex) {
            var dagreEdge = g.edge(e.source, e.target, String(edgeIndex));
            if (!dagreEdge || !dagreEdge.points) return;
            var pts = dagreEdge.points;
            var line = d3.line().x(function(p){return p.x;}).y(function(p){return p.y;}).curve(d3.curveBasis);
            /* A merged edge keeps its members' style; width shows how many. */
            var width = hasHypothesisGroups(e) ? 2.4 : 1.8;
            if (e.multiplicity > 1) width += Math.min(3, (e.multiplicity - 1) * 0.6);
            var edgePath = edgesG.append("path")
                .attr("d", line(pts))
                .attr("fill", "none")
                .attr("stroke", edgeStroke(e))
                .attr("stroke-width", width)
                .attr("stroke-dasharray", edgeDashArray(e))
                .attr("marker-end", edgeMarker(e))
                .attr("data-source", e.source)
                .attr("data-target", e.target)
                .attr("data-predicate", e.predicate);
            edgePath.append("title").text(e.merged ? mergedEdgeTitle(e) : edgeTitle(e));
        });

        /* -- Draw nodes -- */
        view.nodes.forEach(function(n) {
            var dagreNode = g.node(n.id);
            if (!dagreNode) return;
            var nw = dagreNode.width, nh = dagreNode.height;
            var nodeG = nodesG.append("g")
                .attr("transform", "translate(" + dagreNode.x + "," + dagreNode.y + ")")
                .attr("data-node-type", n.node_type)
                .attr("data-node-id", n.id)
                .attr("class", n.is_group ? "pg-group-node" : null)
                .style("cursor", "pointer");

            /* A group is drawn as a stack: a second outline offset behind it. */
            if (n.is_group) {
                var stackG = nodeG.append("g").attr("transform", "translate(5,-5)");
                drawNodeShape(stackG, {node_type: n.node_type, color: "#ffffff"}, nw, nh);
            }
            drawNodeShape(nodeG, n, nw, nh);

            /* Node-type icon badge */
            var nodeIcon = n.is_group ? NODE_TYPE_ICONS[n.node_type] : getNodeIcon(n);
            if (nodeIcon) {
                var iconStroke = NODE_STROKE[n.node_type] || "#d1d5db";
                var iconBadge = nodeG.append("g")
                    .attr("transform", "translate(" + (-nw/2 + 12) + "," + (-nh/2 + 10) + ")")
                    .style("pointer-events", "none");
                iconBadge.append("circle")
                    .attr("r", 9)
                    .attr("fill", "rgba(255,255,255,0.95)")
                    .attr("stroke", iconStroke)
                    .attr("stroke-width", 1.2);
                iconBadge.append("text")
                    .attr("text-anchor", "middle")
                    .attr("dominant-baseline", "central")
                    .attr("font-size", "10px")
                    .attr("font-family", "\"Apple Color Emoji\", \"Segoe UI Emoji\", \"Noto Color Emoji\", system-ui, sans-serif")
                    .text(nodeIcon);
            }

            /* Label text */
            var label = nodeLabel(n);
            var maxChars = Math.floor(nw / 7);
            if (label.length > maxChars) label = label.substring(0, maxChars - 1) + "…";
            nodeG.append("text")
                .attr("text-anchor", "middle")
                .attr("dominant-baseline", "central")
                .attr("y", n.is_group ? -7 : 0)
                .attr("font-size", "11px")
                .attr("font-weight", n.is_group ? 600 : null)
                .attr("font-family", "system-ui, -apple-system, sans-serif")
                .attr("fill", "#1f2937")
                .text(label);

            if (n.is_group) {
                /* Member count, plus how many phenotypes have no causal inlink,
                   so connected and disconnected phenotypes stay distinguishable. */
                var sub = n.members.length + " nodes";
                if (n.unexplained.length) sub += " · " + n.unexplained.length + " not causally linked";
                nodeG.append("text")
                    .attr("text-anchor", "middle")
                    .attr("dominant-baseline", "central")
                    .attr("y", 9)
                    .attr("font-size", "10px")
                    .attr("font-family", "system-ui, -apple-system, sans-serif")
                    .attr("fill", n.unexplained.length ? "#92400e" : "#4b5563")
                    .text(sub);
                var countG = nodeG.append("g")
                    .attr("transform", "translate(" + (nw/2 - 4) + "," + (-nh/2 - 2) + ")")
                    .style("pointer-events", "none");
                countG.append("circle")
                    .attr("r", 10)
                    .attr("fill", "#4f46e5")
                    .attr("stroke", "#fff")
                    .attr("stroke-width", 1.5);
                countG.append("text")
                    .attr("text-anchor", "middle")
                    .attr("dominant-baseline", "central")
                    .attr("font-size", "9px")
                    .attr("font-weight", 700)
                    .attr("fill", "#fff")
                    .text(n.members.length);
            }

            /* PDB structure badge */
            var hasPdb = !n.is_group && n.meta && n.meta.pdb_structures && n.meta.pdb_structures.length;
            if (hasPdb) {
                var badgeG = nodeG.append("g")
                    .attr("transform", "translate(" + (nw/2 - 10) + "," + (-nh/2 - 6) + ")")
                    .style("cursor", "pointer");
                badgeG.append("circle")
                    .attr("r", 9)
                    .attr("fill", "#1e40af")
                    .attr("stroke", "#fff")
                    .attr("stroke-width", 1.5);
                badgeG.append("text")
                    .attr("text-anchor", "middle")
                    .attr("dominant-baseline", "central")
                    .attr("font-size", "9px")
                    .attr("fill", "#fff")
                    .text("3D");
                badgeG.append("title").text(n.meta.pdb_structures.length + " PDB structure(s)");
                badgeG.on("click", function(event) {
                    event.stopPropagation();
                    var pdbId = n.meta.pdb_structures[0].pdb_id;
                    window.open("https://www.rcsb.org/3d-view/" + pdbId, "_blank");
                });
            }

            /* Interaction: hover */
            nodeG.on("mouseenter", function(event) {
                /* A pinned tooltip stays put until the user dismisses it. That
                   includes re-entering the pinned node while its tooltip is open:
                   rebuilding it would move it and scroll it back to the top. A
                   node can also be pinned with no tooltip showing (the return
                   from a card does that), and hovering it then has to show one. */
                if (pinnedNodeId && (pinnedNodeId !== n.id || tooltipEl.classList.contains("is-visible"))) return;
                highlightNode(n.id, true);
                showTooltip(event, n);
            }).on("mouseleave", function() {
                if (pinnedNodeId) return;
                highlightNode(n.id, false);
                hideTooltip();
            }).on("click", function(event) {
                event.stopPropagation();
                pinnedNodeId = n.id;
                highlightNode(n.id, true);
                showTooltip(event, n);
            }).on("dblclick", function(event) {
                /* Stop d3.zoom's double-click zoom; on a group, expand it. */
                event.stopPropagation();
                event.preventDefault();
                if (n.is_group) expandGroup(n.id);
            });
        });

        filterByType();
        renderGroupbar();
    }

    function expandGroup(groupId) {
        expandedGroups[groupId] = true;
        unpinTooltip();
        hideTooltip();
        layoutAndDraw();
    }

    function setGroupModes(modes) {
        groupModes = PathographGrouping.normalizeModes(modes);
        expandedGroups = {};
        unpinTooltip();
        hideTooltip();
        layoutAndDraw();
    }

    function sameModes(a, b) {
        return a.join("|") === b.join("|");
    }

    function modesText(modes) {
        return modes.map(PathographGrouping.modeLabel).join(" + ");
    }

    /* -- Group-by control: mode toggles plus a status line naming the
       grouping currently applied, so a collapsed graph never passes for
       the whole graph. Modes combine; None clears them all. -- */
    var availableModes = PathographGrouping.availableModes(data);

    function renderGroupbar() {
        if (!groupbarEl) return;
        groupbarEl.innerHTML = "";
        groupbarEl.classList.toggle("is-active", groupModes.length > 0);

        var controls = document.createElement("div");
        controls.className = "pg-groupbar-controls";
        controls.setAttribute("role", "group");
        controls.setAttribute("aria-label", "Group pathograph nodes by");
        var title = document.createElement("span");
        title.className = "pg-groupbar-title";
        title.textContent = "Group by";
        controls.appendChild(title);
        PathographGrouping.MODES.forEach(function(m) {
            var isNone = m.key === "none";
            var selected = isNone ? groupModes.length === 0 : groupModes.indexOf(m.key) !== -1;
            var btn = document.createElement("button");
            btn.type = "button";
            btn.className = "pg-group-mode" + (selected ? " is-selected" : "");
            btn.setAttribute("aria-pressed", selected ? "true" : "false");
            btn.textContent = (isNone || !selected ? "" : "✓ ") + m.label;
            if (!isNone && !availableModes[m.key]) {
                btn.disabled = true;
                btn.title = "Nothing in this graph groups this way";
            }
            btn.addEventListener("click", function() {
                if (isNone) {
                    if (groupModes.length) setGroupModes([]);
                } else if (selected) {
                    setGroupModes(groupModes.filter(function(k) { return k !== m.key; }));
                } else {
                    setGroupModes(groupModes.concat([m.key]));
                }
            });
            controls.appendChild(btn);
        });
        if (defaultGroupModes.length && !sameModes(groupModes, defaultGroupModes)) {
            var reset = document.createElement("button");
            reset.type = "button";
            reset.className = "pg-group-collapse";
            reset.textContent = "Back to default";
            reset.title = "Default for this graph: " + modesText(defaultGroupModes);
            reset.addEventListener("click", function() { setGroupModes(defaultGroupModes); });
            controls.appendChild(reset);
        }
        groupbarEl.appendChild(controls);

        var status = document.createElement("div");
        status.className = "pg-groupbar-status";
        status.setAttribute("aria-live", "polite");
        var text;
        if (!groupModes.length) {
            text = "Grouping: off. Showing all " + data.nodes.length + " nodes and " + data.edges.length + " edges.";
        } else {
            var grouped = 0;
            view.groups.forEach(function(gn) { grouped += gn.members.length; });
            text = "Grouping: " + modesText(groupModes) + ". ";
            if (view.groups.length) {
                text += view.groups.length + (view.groups.length === 1 ? " group holds " : " groups hold ") + grouped +
                    " of " + data.nodes.length + " nodes; " + data.edges.length + " edges are drawn as " + view.edges.length + ".";
            } else if (view.expanded.length) {
                text += "Every group is expanded, so all " + data.nodes.length + " nodes are shown.";
            } else {
                text += "Nothing in this graph groups this way, so all " + data.nodes.length + " nodes are shown.";
            }
            if (sameModes(groupModes, defaultGroupModes)) {
                text += " On by default: this graph has more edges than the knowledge-base average (" +
                    grouping.mean_edge_count + "), and this combination draws the fewest.";
            }
            if (view.skipped.length) {
                text += " " + view.skipped.length + (view.skipped.length === 1 ? " group was" : " groups were") +
                    " left open so the main chains stay readable.";
            }
            text += " Click a group to list its members; double-click it to expand.";
        }
        status.appendChild(document.createTextNode(text));
        if (view.expanded.length) {
            var collapseAll = document.createElement("button");
            collapseAll.type = "button";
            collapseAll.className = "pg-group-collapse";
            collapseAll.textContent = "Collapse " + view.expanded.length + " expanded";
            collapseAll.addEventListener("click", function() { setGroupModes(groupModes); });
            status.appendChild(document.createTextNode(" "));
            status.appendChild(collapseAll);
        }
        groupbarEl.appendChild(status);
    }

    /* Click on background clears highlight */
    svg.on("click", function() {
        unpinTooltip();
        clearHighlight();
        hideTooltip();
    });

    /* Escape, or a click anywhere outside the graph, dismisses a pinned tooltip. */
    document.addEventListener("keydown", function(event) {
        if (event.key !== "Escape" || !pinnedNodeId) return;
        unpinTooltip();
        clearHighlight();
        hideTooltip();
    });

    document.addEventListener("click", function(event) {
        if (!pinnedNodeId || container.contains(event.target)) return;
        unpinTooltip();
        clearHighlight();
        hideTooltip();
    });

    /* -- Highlight helpers -- */
    function highlightNode(nodeId, on) {
        if (!on) { clearHighlight(); return; }
        /* Find connected edges */
        var connectedNodes = new Set([nodeId]);
        view.edges.forEach(function(e) {
            if (e.source === nodeId) connectedNodes.add(e.target);
            if (e.target === nodeId) connectedNodes.add(e.source);
        });
        nodesG.selectAll("g[data-node-id]").each(function() {
            var el = d3.select(this);
            var nid = el.attr("data-node-id");
            el.style("opacity", connectedNodes.has(nid) ? 1 : 0.2);
        });
        edgesG.selectAll("path").each(function() {
            var el = d3.select(this);
            var s = el.attr("data-source"), t = el.attr("data-target");
            el.style("opacity", (s === nodeId || t === nodeId) ? 1 : 0.1);
        });
    }

    function clearHighlight() {
        nodesG.selectAll("g[data-node-id]").style("opacity", 1);
        edgesG.selectAll("path").style("opacity", 1);
    }

    /* -- Tooltip -- */
    function showTooltip(event, n) {
        if (n.is_group) { showGroupTooltip(event, n); return; }
        function formatHistopathologyTerm(term) {
            var display = term.preferred_term || term.name || term.term_label || term.term_id || "";
            if (term.term_id && term.term_label && term.term_label !== display) {
                return display + ' -> ' + term.term_id + ' (' + term.term_label + ')';
            }
            if (term.term_id) {
                return display + ' -> ' + term.term_id;
            }
            return display;
        }

        function formatGeneTerm(gene) {
            if (typeof gene === "string") return gene;
            var term = gene.term || {};
            var label = gene.label || gene.preferred_term || gene.term_label || term.label || "";
            var id = gene.id || gene.term_id || term.id || "";
            var modifier = gene.modifier || "";
            var qualifiers = [];
            if (id) qualifiers.push(id);
            if (modifier) qualifiers.push(humanizeEnum(modifier));
            if (label && qualifiers.length && label !== id) return label + ' ' + qualifiers.join(" ");
            return label || id;
        }

                    function formatGenomicRegion(region) {
                var parts = [region.name];
                if (region.chromosomal_region) parts.push(region.chromosomal_region);
                if (region.regulatory_element_type) parts.push(humanizeEnum(region.regulatory_element_type));
                if (region.between_genes && region.between_genes.length) {
                    parts.push("between genes: " + region.between_genes.map(formatGeneTerm).join(", "));
                }
                if (region.within_gene) parts.push("within gene: " + formatGeneTerm(region.within_gene));
                if (region.overlaps_genes && region.overlaps_genes.length) {
                    parts.push("overlaps genes: " + region.overlaps_genes.map(formatGeneTerm).join(", "));
                }
                if (region.adjacent_to_genes && region.adjacent_to_genes.length) {
                    parts.push("abuts genes (shared boundary): " + region.adjacent_to_genes.map(formatGeneTerm).join(", "));
                }
                if (region.description) parts.push(region.description);
                return parts.join("; ");
            }

        function formatGeneticContext(context) {
            var parts = [];
            if (context.gene_terms && context.gene_terms.length) {
                parts.push(context.gene_terms.map(formatGeneTerm).join(", "));
            }
            if (context.complementation_group) parts.push(context.complementation_group);
            if (context.variant_type) parts.push("Variant type: " + context.variant_type);
            if (context.genomic_contexts && context.genomic_contexts.length) {
                parts.push("Genomic context: " + context.genomic_contexts.join(", "));
            }
            if (context.affected_regions && context.affected_regions.length) {
                parts.push("Affected regions (reference genome): " + context.affected_regions.map(formatGenomicRegion).join(" | "));
            }
            if (context.allele_type) parts.push(context.allele_type);
            if (context.variant_origin) parts.push(humanizeEnum(context.variant_origin));
            if (context.allelic_hit_role) parts.push(humanizeEnum(context.allelic_hit_role));
            if (context.allelic_events && context.allelic_events.length) {
                parts.push(context.allelic_events.map(humanizeEnum).join(", "));
            }
            if (context.zygosity) parts.push(humanizeEnum(context.zygosity));
            if (context.functional_impact) parts.push(context.functional_impact);
            if (context.functional_impact_category) parts.push(humanizeEnum(context.functional_impact_category));
            if (context.description) parts.push(context.description);
            return parts.join("; ");
        }

        var html = [];
        var nodeIcon = getNodeIcon(n);
        html.push('<div class="tt-title">' + (nodeIcon ? escapeHtml(nodeIcon) + ' ' : '') + escapeHtml(n.id) + '</div>');
        html.push('<div class="tt-type">' + escapeHtml(NODE_TYPE_LABELS[n.node_type] || n.node_type) + '</div>');
        if (n.description) {
            var desc = n.description;
            if (desc.length > 200) desc = desc.substring(0, 197) + "...";
            html.push('<div class="tt-desc">' + escapeHtml(desc) + '</div>');
        }
        var meta = n.meta || {};
        var metaParts = [];
        if (meta.evidence_count) metaParts.push('<span>Evidence: ' + meta.evidence_count + ' items</span>');
        if (meta.cell_types && meta.cell_types.length) metaParts.push('<span>Cells: ' + escapeHtml(meta.cell_types.join(", ")) + '</span>');
        if (meta.biological_processes && meta.biological_processes.length) metaParts.push('<span>Processes: ' + escapeHtml(meta.biological_processes.join(", ")) + '</span>');
        if (meta.molecular_functions && meta.molecular_functions.length) metaParts.push('<span>Functions: ' + escapeHtml(meta.molecular_functions.join(", ")) + '</span>');
        if (meta.gene_terms && meta.gene_terms.length) metaParts.push('<span>Genes: ' + escapeHtml(meta.gene_terms.map(formatGeneTerm).join(", ")) + '</span>');
        else if (meta.genes && meta.genes.length) metaParts.push('<span>Genes: ' + escapeHtml(meta.genes.join(", ")) + '</span>');
        if (meta.regulatory_target_gene) metaParts.push('<span>Regulatory target: ' + escapeHtml(formatGeneTerm(meta.regulatory_target_gene)) + '</span>');
        if (meta.subtypes && meta.subtypes.length) metaParts.push('<span>Subtypes: ' + escapeHtml(meta.subtypes.join(", ")) + '</span>');
        if (meta.locations && meta.locations.length) metaParts.push('<span>Location: ' + escapeHtml(meta.locations.join(", ")) + '</span>');
        if (meta.association) metaParts.push('<span>Association: ' + escapeHtml(meta.association) + '</span>');
        if (meta.relationship_type) metaParts.push('<span>Gene-disease: ' + escapeHtml(humanizeEnum(meta.relationship_type)) + '</span>');
        if (meta.variant_origin) metaParts.push('<span>Variant origin: ' + escapeHtml(humanizeEnum(meta.variant_origin)) + '</span>');
        if (meta.affected_regions && meta.affected_regions.length) metaParts.push('<span>Affected regions (reference genome): ' + escapeHtml(meta.affected_regions.map(formatGenomicRegion).join(" | ")) + '</span>');
        if (meta.genetic_context) metaParts.push('<span>Genetic context: ' + escapeHtml(formatGeneticContext(meta.genetic_context)) + '</span>');
        if (meta.presence) metaParts.push('<span>Presence: ' + escapeHtml(meta.presence) + '</span>');
        if (meta.specificity) metaParts.push('<span>Specificity: ' + escapeHtml(meta.specificity) + '</span>');
        if (meta.frequency) metaParts.push('<span>Frequency: ' + escapeHtml(meta.frequency) + '</span>');
        if (meta.severity) metaParts.push('<span>Severity: ' + escapeHtml(meta.severity) + '</span>');
        if (meta.role) metaParts.push('<span>Role: ' + escapeHtml(meta.role) + '</span>');
        if (meta.therapeutic_agents && meta.therapeutic_agents.length) metaParts.push('<span>Agents: ' + escapeHtml(meta.therapeutic_agents.join(", ")) + '</span>');
        if (meta.dietary_modifications && meta.dietary_modifications.length) metaParts.push('<span>Diet: ' + escapeHtml(meta.dietary_modifications.join(", ")) + '</span>');
        if (meta.model_type) metaParts.push('<span>Model type: ' + escapeHtml(((n.node_type === "experimental_model" ? getModelTypeIcon(meta.model_type) + ' ' : '')) + humanizeEnum(meta.model_type)) + '</span>');
        if (meta.model_software) metaParts.push('<span>Software: ' + escapeHtml(meta.model_software) + '</span>');
        if (meta.model_format) metaParts.push('<span>Format: ' + escapeHtml(meta.model_format) + '</span>');
        if (meta.namo_type) metaParts.push('<span>NAMO: ' + escapeHtml(meta.namo_type) + '</span>');
        if (meta.conditions && meta.conditions.length) metaParts.push('<span>Conditions: ' + escapeHtml(meta.conditions.join(", ")) + '</span>');
        if (meta.publication) metaParts.push('<span>Publication: ' + escapeHtml(meta.publication) + '</span>');
        if (meta.variant_count) metaParts.push('<span>Variants: ' + meta.variant_count + '</span>');
        if (meta.variant_type) metaParts.push('<span>Variant type: ' + escapeHtml(meta.variant_type) + '</span>');
        if (meta.variant_type_detail) metaParts.push('<span>Variant detail: ' + escapeHtml(meta.variant_type_detail) + '</span>');
        if (meta.genomic_contexts && meta.genomic_contexts.length) metaParts.push('<span>Genomic context: ' + escapeHtml(meta.genomic_contexts.join(", ")) + '</span>');
        if (meta.clinical_significance) metaParts.push('<span>Clinical significance: ' + escapeHtml(meta.clinical_significance) + '</span>');
        if (meta.regulatory_category) {
            var categoryLabel = "Regulatory category: " + meta.regulatory_category;
            if (meta.mechanism_confidence) categoryLabel += " (" + humanizeEnum(meta.mechanism_confidence) + ")";
            metaParts.push('<span>' + escapeHtml(categoryLabel) + '</span>');
        } else if (meta.mechanism_confidence) {
            metaParts.push('<span>Mechanism confidence: ' + escapeHtml(humanizeEnum(meta.mechanism_confidence)) + '</span>');
        }
        if (meta.term_id) metaParts.push('<span>Term: ' + escapeHtml(meta.term_id) + '</span>');
        if (meta.term_label) metaParts.push('<span>Term label: ' + escapeHtml(meta.term_label) + '</span>');
        if (meta.histopathology_terms && meta.histopathology_terms.length) {
            metaParts.push(
                '<span>Histopath: ' + escapeHtml(meta.histopathology_terms.map(formatHistopathologyTerm).join("; ")) + '</span>'
            );
        }
        if (metaParts.length) html.push('<div class="tt-meta">' + metaParts.join("") + '</div>');

        /* Linked experimental models */
        if (meta.experimental_models && meta.experimental_models.length) {
            var modelHtml = '<div style="margin-top:8px; padding-top:6px; border-top:1px solid rgba(255,255,255,0.25);">';
            modelHtml += '<div style="font-size:11px; font-weight:600; color:#5eead4; margin-bottom:4px;">Experimental models</div>';
            meta.experimental_models.forEach(function(model) {
                modelHtml += '<div style="margin:4px 0; font-size:11px;">';
                modelHtml += '<span style="font-weight:600; color:#f9fafb;">' + escapeHtml((getModelTypeIcon(model.model_type) || NODE_TYPE_ICONS.experimental_model) + ' ' + model.name) + '</span>';
                if (model.model_type) {
                    modelHtml += ' <span style="color:#5eead4; font-size:10px; text-transform:uppercase; letter-spacing:0.03em;">'
                        + escapeHtml(humanizeEnum(model.model_type)) + '</span>';
                }
                if (model.description) {
                    modelHtml += '<div style="color:#d1d5db; margin-top:2px; line-height:1.4;">'
                        + escapeHtml(model.description) + '</div>';
                }
                modelHtml += '</div>';
            });
            modelHtml += '</div>';
            html.push(modelHtml);
        }

        /* Linked animal models */
        if (meta.animal_models && meta.animal_models.length) {
            var animalHtml = '<div style="margin-top:8px; padding-top:6px; border-top:1px solid rgba(255,255,255,0.25);">';
            animalHtml += '<div style="font-size:11px; font-weight:600; color:#c4b5fd; margin-bottom:4px;">Animal models</div>';
            meta.animal_models.forEach(function(model) {
                animalHtml += '<div style="margin:4px 0; font-size:11px;">';
                animalHtml += '<span style="font-weight:600; color:#f9fafb;">' + escapeHtml('🐁 ' + model.name) + '</span>';
                if (model.relationship) {
                    animalHtml += ' <span style="color:#c4b5fd; font-size:10px; text-transform:uppercase; letter-spacing:0.03em;">'
                        + escapeHtml(humanizeEnum(model.relationship)) + '</span>';
                }
                if (model.species) {
                    animalHtml += ' <span style="color:#d1d5db; font-style:italic;">' + escapeHtml(model.species) + '</span>';
                }
                if (model.description) {
                    animalHtml += '<div style="color:#d1d5db; margin-top:2px; line-height:1.4;">'
                        + escapeHtml(model.description) + '</div>';
                }
                animalHtml += '</div>';
            });
            animalHtml += '</div>';
            html.push(animalHtml);
        }

        if (meta.computational_models && meta.computational_models.length) {
            var compHtml = '<div style="margin-top:8px; padding-top:6px; border-top:1px solid rgba(255,255,255,0.25);">';
            compHtml += '<div style="font-size:11px; font-weight:600; color:#bef264; margin-bottom:4px;">Computational models</div>';
            meta.computational_models.forEach(function(model) {
                compHtml += '<div style="margin:4px 0; font-size:11px;">';
                compHtml += '<span style="font-weight:600; color:#f9fafb;">' + escapeHtml((NODE_TYPE_ICONS.computational_model || "") + ' ' + model.name) + '</span>';
                if (model.model_type) {
                    compHtml += ' <span style="color:#bef264; font-size:10px; text-transform:uppercase; letter-spacing:0.03em;">'
                        + escapeHtml(humanizeEnum(model.model_type)) + '</span>';
                }
                if (model.model_software) {
                    compHtml += ' <span style="color:#d1d5db;">' + escapeHtml(model.model_software) + '</span>';
                }
                if (model.description) {
                    compHtml += '<div style="color:#d1d5db; margin-top:2px; line-height:1.4;">'
                        + escapeHtml(model.description) + '</div>';
                }
                compHtml += '</div>';
            });
            compHtml += '</div>';
            html.push(compHtml);
        }

        if (meta.readouts && meta.readouts.length) {
            var readoutHtml = '<div style="margin-top:8px; padding-top:6px; border-top:1px solid rgba(255,255,255,0.25);">';
            readoutHtml += '<div style="font-size:11px; font-weight:600; color:#a5b4fc; margin-bottom:4px;">Biomarker readouts</div>';
            meta.readouts.forEach(function(readout) {
                readoutHtml += '<div style="margin:4px 0; font-size:11px;">';
                readoutHtml += '<span style="font-weight:600; color:#e0e7ff;">' + escapeHtml(readout.target) + '</span>';
                if (readout.relationship) {
                    readoutHtml += ' <span style="color:#a5b4fc; font-size:10px; text-transform:uppercase; letter-spacing:0.03em;">'
                        + escapeHtml(humanizeEnum(readout.relationship)) + '</span>';
                }
                if (readout.direction) {
                    readoutHtml += ' <span style="color:#fcd34d; font-size:10px; text-transform:uppercase; letter-spacing:0.03em;">'
                        + escapeHtml(humanizeEnum(readout.direction)) + '</span>';
                }
                if (readout.endpoint_context) {
                    readoutHtml += ' <span style="color:#d1d5db;">' + escapeHtml(humanizeEnum(readout.endpoint_context)) + '</span>';
                }
                if (readout._regulatory_endpoints && readout._regulatory_endpoints.length) {
                    readoutHtml += '<div style="margin-top:3px; color:#c7d2fe; line-height:1.35;">';
                    readout._regulatory_endpoints.forEach(function(endpoint) {
                        readoutHtml += '<div>FDA ' + escapeHtml(endpoint.row_id || '');
                        if (endpoint.endpoint_validation_level) {
                            readoutHtml += ' · ' + escapeHtml(humanizeEnum(endpoint.endpoint_validation_level));
                        }
                        if (endpoint.surrogate_endpoint) {
                            readoutHtml += '<div style="color:#d1d5db;">' + escapeHtml(endpoint.surrogate_endpoint) + '</div>';
                        }
                        readoutHtml += '</div>';
                    });
                    readoutHtml += '</div>';
                }
                if (readout.interpretation || readout.description) {
                    readoutHtml += '<div style="color:#d1d5db; margin-top:2px; line-height:1.4;">'
                        + escapeHtml(readout.interpretation || readout.description) + '</div>';
                }
                readoutHtml += '</div>';
            });
            readoutHtml += '</div>';
            html.push(readoutHtml);
        }

        if (meta.reports_on && meta.reports_on.length) {
            var reportsHtml = '<div style="margin-top:8px; padding-top:6px; border-top:1px solid rgba(255,255,255,0.25);">';
            reportsHtml += '<div style="font-size:11px; font-weight:600; color:#a5b4fc; margin-bottom:4px;">Reports on (investigation readout)</div>';
            meta.reports_on.forEach(function(readout) {
                reportsHtml += '<div style="margin:4px 0; font-size:11px;">';
                reportsHtml += '<span style="font-weight:600; color:#e0e7ff;">' + escapeHtml(readout.target) + '</span>';
                if (readout.relationship) {
                    reportsHtml += ' <span style="color:#a5b4fc; font-size:10px; text-transform:uppercase; letter-spacing:0.03em;">'
                        + escapeHtml(humanizeEnum(readout.relationship)) + '</span>';
                }
                if (readout.direction) {
                    reportsHtml += ' <span style="color:#fcd34d; font-size:10px; text-transform:uppercase; letter-spacing:0.03em;">'
                        + escapeHtml(humanizeEnum(readout.direction)) + '</span>';
                }
                if (readout.endpoint_context) {
                    reportsHtml += ' <span style="color:#d1d5db;">' + escapeHtml(humanizeEnum(readout.endpoint_context)) + '</span>';
                }
                if (readout.interpretation || readout.description) {
                    reportsHtml += '<div style="color:#d1d5db; margin-top:2px; line-height:1.4;">'
                        + escapeHtml(readout.interpretation || readout.description) + '</div>';
                }
                reportsHtml += '</div>';
            });
            reportsHtml += '</div>';
            html.push(reportsHtml);
        }

        /* PDB structures in tooltip */
        if (meta.pdb_structures && meta.pdb_structures.length) {
            var pdbHtml = '<div style="margin-top:8px; padding-top:6px; border-top:1px solid rgba(255,255,255,0.25);">';
            pdbHtml += '<div style="font-size:11px; font-weight:600; color:#93c5fd; margin-bottom:4px;">3D Structures</div>';
            meta.pdb_structures.forEach(function(s) {
                pdbHtml += '<div style="margin:3px 0; font-size:11px;">';
                pdbHtml += '<a href="https://www.rcsb.org/3d-view/' + escapeHtml(s.pdb_id)
                    + '" target="_blank" style="color:#93c5fd; font-weight:600; text-decoration:underline;">'
                    + escapeHtml(s.pdb_id) + '</a>';
                if (s.ligand) pdbHtml += ' <span style="color:#92400e; background:#fef3c7; padding:1px 4px; border-radius:3px; font-size:10px;">' + escapeHtml(s.ligand) + '</span>';
                if (s.target_protein) pdbHtml += ' <span style="color:#d1d5db;">→ ' + escapeHtml(s.target_protein) + '</span>';
                if (s.method) pdbHtml += ' <span style="color:#9ca3af; font-size:10px;">(' + escapeHtml(s.method);
                if (s.resolution_angstrom) pdbHtml += ', ' + s.resolution_angstrom + 'Å';
                if (s.method) pdbHtml += ')</span>';
                pdbHtml += '</div>';
            });
            pdbHtml += '</div>';
            html.push(pdbHtml);
        }

        var isPinned = pinnedNodeId === n.id;
        /* The jump control sits in a footer outside the scrolling body, so
           it stays reachable however long the node's content is. */
        var foot = "";
        if (findCardForNode(n.id, n.node_type)) {
            if (isPinned) {
                foot = '<button type="button" class="tt-jump">Jump to details \u2193</button>';
            } else {
                foot = '<div class="tt-hint">Click to pin and jump to details</div>';
            }
        }

        tooltipEl.innerHTML = '<div class="tt-body">' + html.join("") + '</div>'
            + (foot ? '<div class="tt-foot">' + foot + '</div>' : "");
        tooltipEl.classList.toggle("is-pinned", isPinned);
        var jumpBtn = tooltipEl.querySelector(".tt-jump");
        if (jumpBtn) {
            jumpBtn.addEventListener("click", function(clickEvent) {
                clickEvent.stopPropagation();
                jumpToCard(n.id, n.node_type);
            });
        }
        tooltipEl.style.opacity = "1";
        tooltipEl.classList.add("is-visible");

        placeTooltip(event);
    }

    /* A group's tooltip lists its members, each still one click from its
       card, so grouping never hides evidence. */
    function showGroupTooltip(event, n) {
        var isPinned = pinnedNodeId === n.id;
        var html = [];
        html.push('<div class="tt-title">' + escapeHtml((NODE_TYPE_ICONS[n.node_type] || "") + " " + n.label) + '</div>');
        html.push('<div class="tt-type">Group \u00b7 ' + escapeHtml(PathographGrouping.modeLabel(n.group_mode)) + '</div>');
        var metaParts = ['<span>' + n.members.length + ' nodes</span>'];
        if (n.internal_edges) metaParts.push('<span>' + n.internal_edges + ' edges inside the group</span>');
        if (n.unexplained.length) metaParts.push('<span>' + n.unexplained.length + ' phenotype(s) with no causal inlink, marked \u25cb</span>');
        html.push('<div class="tt-meta">' + metaParts.join("") + '</div>');
        var unexplained = {};
        n.unexplained.forEach(function(id) { unexplained[id] = true; });
        html.push('<ul class="tt-members">');
        n.members.forEach(function(m, i) {
            var mark = unexplained[m.id] ? "\u25cb " : "";
            var text = escapeHtml(mark + m.id);
            if (isPinned && findCardForNode(m.id, m.node_type)) {
                html.push('<li><button type="button" class="tt-member" data-member="' + i + '">' + text + '</button></li>');
            } else {
                html.push('<li>' + text + '</li>');
            }
        });
        html.push('</ul>');
        var foot = isPinned
            ? '<button type="button" class="tt-jump tt-expand">Expand group</button>'
            : '<div class="tt-hint">Click to pin and jump to a member; double-click to expand</div>';
        tooltipEl.innerHTML = '<div class="tt-body">' + html.join("") + '</div>'
            + '<div class="tt-foot">' + foot + '</div>';
        tooltipEl.classList.toggle("is-pinned", isPinned);
        Array.prototype.forEach.call(tooltipEl.querySelectorAll(".tt-member"), function(btn) {
            btn.addEventListener("click", function(clickEvent) {
                clickEvent.stopPropagation();
                var member = n.members[Number(btn.getAttribute("data-member"))];
                jumpToCard(member.id, member.node_type);
            });
        });
        var expandBtn = tooltipEl.querySelector(".tt-expand");
        if (expandBtn) {
            expandBtn.addEventListener("click", function(clickEvent) {
                clickEvent.stopPropagation();
                expandGroup(n.id);
            });
        }
        tooltipEl.style.opacity = "1";
        tooltipEl.classList.add("is-visible");
        placeTooltip(event);
    }

    function placeTooltip(event) {
        /* Position relative to container. The tooltip is clamped to the
           container (which clips its overflow) using its measured size, so
           a long one scrolls inside itself instead of running off the edge
           and taking the jump button with it. */
        var rect = container.getBoundingClientRect();
        tooltipEl.style.maxHeight = Math.max(120, rect.height - 8) + "px";
        /* Measure from the origin: a box still carrying the previous node's
           left is shrunk to the space to its right, and measures too narrow. */
        tooltipEl.style.left = "0px";
        tooltipEl.style.top = "0px";
        var ttWidth = tooltipEl.offsetWidth;
        var ttHeight = tooltipEl.offsetHeight;
        var x = event.clientX - rect.left + 14;
        var y = event.clientY - rect.top + 14;
        if (x + ttWidth + 4 > rect.width) x = x - ttWidth - 28;
        x = Math.max(4, Math.min(x, rect.width - ttWidth - 4));
        if (y + ttHeight + 4 > rect.height) y = rect.height - ttHeight - 4;
        y = Math.max(4, y);
        tooltipEl.style.left = x + "px";
        tooltipEl.style.top = y + "px";
        var bodyEl = tooltipEl.querySelector(".tt-body");
        if (bodyEl) bodyEl.scrollTop = 0;
    }

    function hideTooltip() {
        tooltipEl.style.opacity = "0";
        tooltipEl.classList.remove("is-pinned");
        tooltipEl.classList.remove("is-visible");
    }

    function unpinTooltip() {
        pinnedNodeId = null;
    }

    function escapeHtml(str) {
        var div = document.createElement("div");
        div.appendChild(document.createTextNode(str));
        return div.innerHTML;
    }

    /* -- Legend -- */
    var typesInGraph = {};
    data.nodes.forEach(function(n) { typesInGraph[n.node_type] = n.color; });
    var activeTypes = new Set(Object.keys(typesInGraph));

    Object.keys(typesInGraph).forEach(function(type) {
        var item = document.createElement("label");
        item.className = "pathograph-legend-item";
        item.setAttribute("data-type", type);
        var checkbox = document.createElement("input");
        checkbox.type = "checkbox";
        checkbox.checked = true;
        checkbox.setAttribute("aria-label", "Toggle " + (NODE_TYPE_LABELS[type] || type));
        item.appendChild(checkbox);
        var swatch = document.createElement("div");
        swatch.className = "pathograph-legend-swatch";
        swatch.style.background = typesInGraph[type];
        swatch.style.borderColor = NODE_STROKE[type] || "#d1d5db";
        item.appendChild(swatch);
        var label = document.createElement("span");
        var icon = NODE_TYPE_ICONS[type] || "";
        label.textContent = (icon ? icon + " " : "") + (NODE_TYPE_LABELS[type] || type);
        item.appendChild(label);
        checkbox.addEventListener("change", function() {
            if (checkbox.checked) {
                activeTypes.add(type);
                item.classList.remove("dimmed");
            } else {
                activeTypes.delete(type);
                item.classList.add("dimmed");
            }
            filterByType();
        });
        legendEl.appendChild(item);
    });

    function filterByType() {
        nodesG.selectAll("g[data-node-id]").each(function() {
            var el = d3.select(this);
            var t = el.attr("data-node-type");
            el.style("display", activeTypes.has(t) ? null : "none");
        });
        edgesG.selectAll("path").each(function() {
            var el = d3.select(this);
            var sNode = nodeMap[el.attr("data-source")];
            var tNode = nodeMap[el.attr("data-target")];
            var sVis = sNode && activeTypes.has(sNode.node_type);
            var tVis = tNode && activeTypes.has(tNode.node_type);
            el.style("display", (sVis && tVis) ? null : "none");
        });
    }

    layoutAndDraw();
    /* The graph is drawn by an inline script partway down the page, so the
       cards below it have not been parsed yet. Wait for them. */
    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", addReturnButtons);
    } else {
        addReturnButtons();
    }

    /* -- Return to pathograph --
       Each card that has a node in this graph gets a small button in its
       top-right corner. It scrolls back up to the graph and highlights that
       card's node, so a reader who jumped down from a tooltip can find their
       place again. Cards with no node here get no button. */
    function findNodeForCard(card) {
        var name = card.getAttribute("data-dismech-node");
        var type = canonicalKind(card.getAttribute("data-dismech-type"));
        var fallback = null;
        for (var i = 0; i < data.nodes.length; i++) {
            var n = data.nodes[i];
            if (n.id !== name) continue;
            if (canonicalKind(n.node_type) === type) return n;
            if (!fallback) fallback = n;
        }
        return fallback;
    }

    function addReturnButtons() {
        var cards = document.querySelectorAll("[data-dismech-node]");
        for (var i = 0; i < cards.length; i++) {
            var card = cards[i];
            if (card.querySelector(":scope > .pg-return, :scope > .pg-absent")) continue;
            var node = findNodeForCard(card);
            if (!node) {
                /* The graph only draws items joined to it by a curated link.
                   Say so, rather than leave the reader hunting for a button. */
                var note = document.createElement("span");
                note.className = "pg-absent";
                note.textContent = "Not in pathograph";
                note.title = "Not drawn in the pathograph: no curated causal link "
                    + "connects this item to the rest of the graph yet.";
                card.classList.add("has-pg-absent");
                card.insertBefore(note, card.firstChild);
                continue;
            }
            var btn = document.createElement("button");
            btn.type = "button";
            btn.className = "pg-return";
            /* Most cards sit below the graph, but some sections come before
               it, so the arrow points whichever way the graph actually is. */
            var graphIsBelow = card.compareDocumentPosition(container) & Node.DOCUMENT_POSITION_FOLLOWING;
            btn.textContent = (graphIsBelow ? "↓" : "↑") + " Pathograph";
            btn.title = "Return to the pathograph";
            btn.setAttribute("aria-label", "Return to " + node.id + " in the pathograph");
            btn.addEventListener("click", (function(nodeId) {
                return function(event) {
                    /* The document-level click handler would otherwise unpin
                       the node as soon as this click bubbles up to it. */
                    event.stopPropagation();
                    returnToNode(nodeId);
                };
            })(node.id));
            card.classList.add("has-pg-return");
            card.insertBefore(btn, card.firstChild);
        }
    }

    /* The node may be drawn on its own, folded into a group, or hidden by a
       legend checkbox. Return whichever drawn id stands for it. */
    function drawnIdFor(nodeId) {
        var node = nodeMap[nodeId];
        if (node && !activeTypes.has(node.node_type)) {
            var box = legendEl.querySelector('[data-type="' + CSS.escape(node.node_type) + '"] input');
            if (box) { box.checked = true; box.dispatchEvent(new Event("change")); }
        }
        if (view.nodes.some(function(n) { return n.id === nodeId; })) return nodeId;
        var group = (view.groups || []).filter(function(gn) {
            return gn.members.some(function(m) { return m.id === nodeId; });
        })[0];
        return group ? group.id : null;
    }

    function returnToNode(nodeId) {
        container.scrollIntoView({behavior: "smooth", block: "start"});
        svg.call(zoom.transform, d3.zoomIdentity);
        var drawnId = drawnIdFor(nodeId);
        if (!drawnId) return;
        hideTooltip();
        pinnedNodeId = drawnId;
        highlightNode(drawnId, true);
        var nodeEl = nodesG.select('g[data-node-id="' + CSS.escape(drawnId) + '"]').node();
        if (!nodeEl) return;
        nodeEl.classList.remove("pg-return-pulse");
        void nodeEl.getBoundingClientRect(); /* restart the animation on a repeat return */
        nodeEl.classList.add("pg-return-pulse");
        window.setTimeout(function() { nodeEl.classList.remove("pg-return-pulse"); }, 2500);
    }
}