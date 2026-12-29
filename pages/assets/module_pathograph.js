var NODE_SHAPES = {
    pathophysiology: "roundrect",
    phenotype: "ellipse",
    environmental: "diamond",
    genetic: "hexagon",
    treatment: "rect",
    biochemical: "circle",
    experimental_model: "roundrect",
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
    orphan: "?"
};

function isReadoutEdge(edgeData) {
    return edgeData && edgeData.predicate === "readout";
}

function humanizeEnum(value) {
    return String(value || "").replace(/_/g, " ").toLowerCase().replace(/\b\w/g, function(c) {
        return c.toUpperCase();
    });
}

/* Treatment links curated as not working or as harmful; same styles as the
   disorder page (#10151). */
var NEGATIVE_TREATMENT_EDGE_STYLES = {
    no_effect_on: {stroke: "#b91c1c", dash: "2 3", marker: "pg-arrow-no-effect"},
    worsens:      {stroke: "#b45309", dash: "5 3", marker: "pg-arrow-worsens"}
};

function edgeStroke(edgeData) {
    if (edgeData.is_orphan) return "#dc2626";
    var negative = NEGATIVE_TREATMENT_EDGE_STYLES[edgeData.predicate];
    if (negative) return negative.stroke;
    if (isReadoutEdge(edgeData)) return "#4f46e5";
    return "#9ca3af";
}

function edgeDashArray(edgeData) {
    if (edgeData.is_orphan) return "6 4";
    var negative = NEGATIVE_TREATMENT_EDGE_STYLES[edgeData.predicate];
    if (negative) return negative.dash;
    if (isReadoutEdge(edgeData)) return "3 4";
    return "none";
}

function edgeMarker(edgeData) {
    if (edgeData.is_orphan) return "url(#pg-arrow-orphan)";
    var negative = NEGATIVE_TREATMENT_EDGE_STYLES[edgeData.predicate];
    if (negative) return "url(#" + negative.marker + ")";
    if (isReadoutEdge(edgeData)) return "url(#pg-arrow-readout)";
    return "url(#pg-arrow)";
}

function edgeTitle(edgeData) {
    var parts = [edgeData.source + " -> " + edgeData.target];
    if (edgeData.predicate) parts.push(humanizeEnum(edgeData.predicate));
    if (edgeData.relationship) parts.push(humanizeEnum(edgeData.relationship));
    if (edgeData.direction) parts.push("direction: " + humanizeEnum(edgeData.direction));
    if (edgeData.endpoint_context) parts.push("context: " + humanizeEnum(edgeData.endpoint_context));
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
    if (!container || !svgEl || !tooltipEl || !legendEl) return;
    if (!data || !data.nodes || !data.nodes.length) return;

    var g = new dagre.graphlib.Graph({ multigraph: true });
    g.setGraph({ rankdir: "LR", nodesep: 40, ranksep: 80, marginx: 30, marginy: 30 });
    g.setDefaultEdgeLabel(function() { return {}; });

    /* Node id of the tooltip the user clicked (pinned), if any. */
    var pinnedNodeId = null;

    var nodeMap = {};
    data.nodes.forEach(function(n) {
        nodeMap[n.id] = n;
        var labelLen = n.id.length;
        var w = Math.max(120, Math.min(220, labelLen * 8 + 30));
        var h = 44;
        g.setNode(n.id, { width: w, height: h, label: n.id });
    });
    data.edges.forEach(function(e, edgeIndex) {
        // Different roles may connect the same variant and gene.
        g.setEdge(e.source, e.target, {}, String(edgeIndex));
    });
    dagre.layout(g);

    var graphInfo = g.graph();
    var totalW = graphInfo.width + 60;
    var totalH = graphInfo.height + 60;

    var svg = d3.select(svgEl)
        .attr("viewBox", "0 0 " + totalW + " " + totalH)
        .attr("preserveAspectRatio", "xMidYMid meet")
        .style("min-height", Math.min(totalH, 600) + "px");

    var rootG = svg.append("g").attr("class", "pathograph-root");

    var zoom = d3.zoom()
        .scaleExtent([0.3, 3])
        .on("zoom", function(event) {
            rootG.attr("transform", event.transform);
        });
    svg.call(zoom);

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

    svg.select("defs").append("marker")
        .attr("id", "pg-arrow-no-effect")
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

    var edgesG = rootG.append("g").attr("class", "pg-edges");
    data.edges.forEach(function(e, edgeIndex) {
        var dagreEdge = g.edge(e.source, e.target, String(edgeIndex));
        if (!dagreEdge || !dagreEdge.points) return;
        var pts = dagreEdge.points;
        var line = d3.line().x(function(p){return p.x;}).y(function(p){return p.y;}).curve(d3.curveBasis);
        var edgePath = edgesG.append("path")
            .attr("d", line(pts))
            .attr("fill", "none")
            .attr("stroke", edgeStroke(e))
            .attr("stroke-width", 1.8)
            .attr("stroke-dasharray", edgeDashArray(e))
            .attr("marker-end", edgeMarker(e))
            .attr("data-source", e.source)
            .attr("data-target", e.target)
            .attr("data-predicate", e.predicate);
        edgePath.append("title").text(edgeTitle(e));
    });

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
            sel.append("rect")
                .attr("x", -w/2).attr("y", -h/2).attr("width", w).attr("height", h)
                .attr("rx", 8).attr("ry", 8)
                .attr("fill", nodeData.color).attr("stroke", stroke).attr("stroke-width", 1.5)
                .attr("stroke-dasharray", strokeDash);
        }
    }

    var nodesG = rootG.append("g").attr("class", "pg-nodes");
    data.nodes.forEach(function(n) {
        var dagreNode = g.node(n.id);
        if (!dagreNode) return;
        var nw = dagreNode.width, nh = dagreNode.height;
        var nodeG = nodesG.append("g")
            .attr("transform", "translate(" + dagreNode.x + "," + dagreNode.y + ")")
            .attr("data-node-type", n.node_type)
            .attr("data-node-id", n.id)
            .style("cursor", "pointer");

        drawNodeShape(nodeG, n, nw, nh);

        var nodeIcon = NODE_TYPE_ICONS[n.node_type] || "";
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

        var label = n.id;
        var maxChars = Math.floor(nw / 7);
        if (label.length > maxChars) label = label.substring(0, maxChars - 1) + "\u2026";
        nodeG.append("text")
            .attr("text-anchor", "middle")
            .attr("dominant-baseline", "central")
            .attr("font-size", "11px")
            .attr("font-family", "system-ui, -apple-system, sans-serif")
            .attr("fill", "#1f2937")
            .text(label);

        nodeG.on("mouseenter", function(event) {
            /* A pinned tooltip stays put until the user dismisses it. That
               includes re-entering the pinned node while its tooltip is open:
               rebuilding it would move it and scroll it back to the top. A
               node pinned with no tooltip showing still shows one on hover;
               the same condition as the disorder pathograph. */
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
        });
    });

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

    function highlightNode(nodeId, on) {
        if (!on) { clearHighlight(); return; }
        var connectedNodes = new Set([nodeId]);
        data.edges.forEach(function(e) {
            if (e.source === nodeId) connectedNodes.add(e.target);
            if (e.target === nodeId) connectedNodes.add(e.source);
        });
        nodesG.selectAll("g").each(function() {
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
        nodesG.selectAll("g").style("opacity", 1);
        edgesG.selectAll("path").style("opacity", 1);
    }

    function showTooltip(event, n) {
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
        var nodeIcon = NODE_TYPE_ICONS[n.node_type] || "";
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
        if (meta.subtypes && meta.subtypes.length) metaParts.push('<span>Subtypes: ' + escapeHtml(meta.subtypes.join(", ")) + '</span>');
        if (meta.locations && meta.locations.length) metaParts.push('<span>Location: ' + escapeHtml(meta.locations.join(", ")) + '</span>');
        if (meta.association) metaParts.push('<span>Association: ' + escapeHtml(meta.association) + '</span>');
        if (meta.relationship_type) metaParts.push('<span>Gene-disease: ' + escapeHtml(humanizeEnum(meta.relationship_type)) + '</span>');
        if (meta.variant_origin) metaParts.push('<span>Variant origin: ' + escapeHtml(humanizeEnum(meta.variant_origin)) + '</span>');
        if (meta.affected_regions && meta.affected_regions.length) metaParts.push('<span>Affected regions (reference genome): ' + escapeHtml(meta.affected_regions.map(formatGenomicRegion).join(" | ")) + '</span>');
        if (meta.genetic_context) metaParts.push('<span>Genetic context: ' + escapeHtml(formatGeneticContext(meta.genetic_context)) + '</span>');
        if (meta.regulatory_category) {
            var categoryLabel = "Regulatory category: " + meta.regulatory_category;
            if (meta.mechanism_confidence) categoryLabel += " (" + humanizeEnum(meta.mechanism_confidence) + ")";
            metaParts.push('<span>' + escapeHtml(categoryLabel) + '</span>');
        } else if (meta.mechanism_confidence) {
            metaParts.push('<span>Mechanism confidence: ' + escapeHtml(humanizeEnum(meta.mechanism_confidence)) + '</span>');
        }
        if (meta.presence) metaParts.push('<span>Presence: ' + escapeHtml(meta.presence) + '</span>');
        if (meta.specificity) metaParts.push('<span>Specificity: ' + escapeHtml(meta.specificity) + '</span>');
        if (meta.frequency) metaParts.push('<span>Frequency: ' + escapeHtml(meta.frequency) + '</span>');
        if (meta.severity) metaParts.push('<span>Severity: ' + escapeHtml(meta.severity) + '</span>');
        if (meta.role) metaParts.push('<span>Role: ' + escapeHtml(meta.role) + '</span>');
        if (meta.conditions && meta.conditions.length) metaParts.push('<span>Conditions: ' + escapeHtml(meta.conditions.join(", ")) + '</span>');
        if (meta.publication) metaParts.push('<span>Publication: ' + escapeHtml(meta.publication) + '</span>');
        if (meta.term_id) metaParts.push('<span>Term: ' + escapeHtml(meta.term_id) + '</span>');
        if (meta.term_label) metaParts.push('<span>Term label: ' + escapeHtml(meta.term_label) + '</span>');
        if (metaParts.length) html.push('<div class="tt-meta">' + metaParts.join("") + '</div>');

        if (meta.readouts && meta.readouts.length) {
            var readoutHtml = '<div style="margin-top:8px; padding-top:6px; border-top:1px solid rgba(255,255,255,0.16);">';
            readoutHtml += '<div style="font-size:11px; font-weight:600; color:#c7d2fe; margin-bottom:4px;">Biomarker readouts</div>';
            meta.readouts.forEach(function(readout) {
                readoutHtml += '<div style="margin:4px 0; font-size:11px;">';
                readoutHtml += '<span style="font-weight:600; color:#e0e7ff;">' + escapeHtml(readout.target) + '</span>';
                if (readout.relationship) {
                    readoutHtml += ' <span style="color:#c7d2fe; font-size:10px; text-transform:uppercase; letter-spacing:0.03em;">'
                        + escapeHtml(humanizeEnum(readout.relationship)) + '</span>';
                }
                if (readout.direction) {
                    readoutHtml += ' <span style="color:#fde68a; font-size:10px; text-transform:uppercase; letter-spacing:0.03em;">'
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

    var typesInGraph = {};
    data.nodes.forEach(function(n) {
        typesInGraph[n.node_type] = n.color;
    });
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
        nodesG.selectAll("g").each(function() {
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
}