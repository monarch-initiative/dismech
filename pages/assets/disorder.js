/* Shared client-side behavior for DisMech disorder pages. */

/* Phenotype category TOC & expand/collapse all */
(function() {
    document.querySelectorAll('.pheno-toc-pill').forEach(function(pill) {
        pill.addEventListener('click', function() {
            var target = document.getElementById(pill.dataset.target);
            if (target) {
                target.open = true;
                target.scrollIntoView({behavior: 'smooth', block: 'start'});
            }
        });
    });
    var btn = document.getElementById('phenoToggleAll');
    if (btn) {
        btn.addEventListener('click', function() {
            var groups = document.querySelectorAll('.phenotype-category-group');
            var anyOpen = Array.from(groups).some(function(g) { return g.open; });
            groups.forEach(function(g) { g.open = !anyOpen; });
            btn.textContent = anyOpen ? 'Expand all' : 'Collapse all';
        });
    }
})();

/* Lazy-loaded Source YAML panel */
window.toggleYaml = function() {
    var content = document.getElementById('yamlContent');
    var toggleText = document.getElementById('yamlToggleText');
    if (!content) return;
    content.classList.toggle('show');
    var isOpen = content.classList.contains('show');
    if (toggleText) {
        toggleText.textContent = isOpen ? 'click to hide' : 'click to show';
    }
    if (!isOpen || content.dataset.loaded === 'true' || content.dataset.loading === 'true') {
        return;
    }
    var preview = content.querySelector('.yaml-preview');
    var primaryUrl = content.dataset.yamlUrl;
    var fallbackUrl = content.dataset.yamlFallbackUrl;
    var sourceUrl = content.dataset.sourceUrl;
    if (!preview || !primaryUrl) {
        content.dataset.loaded = 'true';
        return;
    }
    content.dataset.loading = 'true';
    preview.textContent = 'Loading source YAML\u2026';

    function fetchText(url) {
        return fetch(url).then(function(resp) {
            if (!resp.ok) {
                throw new Error('HTTP ' + resp.status);
            }
            return resp.text();
        });
    }

    fetchText(primaryUrl)
        .catch(function() {
            if (fallbackUrl) {
                return fetchText(fallbackUrl);
            }
            throw new Error('YAML unavailable');
        })
        .then(function(text) {
            preview.textContent = text;
            content.dataset.loaded = 'true';
            content.dataset.loading = 'false';
        })
        .catch(function() {
            content.dataset.loading = 'false';
            preview.textContent = '';
            var msg = document.createTextNode('Could not load source YAML inline. ');
            preview.appendChild(msg);
            if (sourceUrl) {
                var link = document.createElement('a');
                link.href = sourceUrl;
                link.target = '_blank';
                link.rel = 'noopener noreferrer';
                link.textContent = 'View source YAML on GitHub';
                preview.appendChild(link);
            }
        });
};

/* Lazy-loaded Deep Research report panel */
var _lazyReportSeq = 0;
window.toggleLiteratureReport = function(toggleEl) {
    var body = toggleEl.nextElementSibling;
    if (!body) return;
    body.classList.toggle('show');
    var isOpen = body.classList.contains('show');
    var indicator = toggleEl.querySelector('.toggle-indicator');
    if (indicator) {
        indicator.textContent = isOpen ? '\u25be' : '\u25b8';
    }
    var reportUrl = body.dataset.reportUrl;
    if (!isOpen || !reportUrl || body.dataset.loaded === 'true' || body.dataset.loading === 'true') {
        return;
    }
    var contentEl = body.querySelector('.report-content');
    if (!contentEl) return;
    var sourceUrl = body.dataset.reportSourceUrl;
    body.dataset.loading = 'true';
    contentEl.innerHTML = '<p class="lazy-load-status">Loading report\u2026</p>';

    fetch(reportUrl)
        .then(function(resp) {
            if (!resp.ok) {
                throw new Error('HTTP ' + resp.status);
            }
            return resp.text();
        })
        .then(function(htmlText) {
            var doc = new DOMParser().parseFromString(htmlText, 'text/html');
            var article = doc.querySelector('article.report-body');
            if (!article) {
                throw new Error('Report body not found');
            }
            // Scope in-report anchor IDs (e.g. #ref-1) so opening multiple
            // reports on one disorder page never creates duplicate IDs.
            var prefix = 'dr-' + (++_lazyReportSeq) + '-';
            var idMap = Object.create(null);
            article.querySelectorAll('[id]').forEach(function(el) {
                var oldId = el.getAttribute('id');
                if (oldId) {
                    var newId = prefix + oldId;
                    idMap[oldId] = newId;
                    el.setAttribute('id', newId);
                }
            });
            article.querySelectorAll('a[href^="#"]').forEach(function(a) {
                var target = a.getAttribute('href').slice(1);
                if (idMap[target]) {
                    a.setAttribute('href', '#' + idMap[target]);
                }
            });
            contentEl.innerHTML = article.innerHTML;
            body.dataset.loaded = 'true';
            body.dataset.loading = 'false';
        })
        .catch(function() {
            body.dataset.loading = 'false';
            contentEl.textContent = '';
            var p = document.createElement('p');
            p.className = 'lazy-load-status';
            p.appendChild(document.createTextNode('Could not load report inline. '));
            var link = document.createElement('a');
            link.href = reportUrl;
            link.textContent = 'Open standalone report page';
            p.appendChild(link);
            if (sourceUrl) {
                p.appendChild(document.createTextNode(' \u00b7 '));
                var srcLink = document.createElement('a');
                srcLink.href = sourceUrl;
                srcLink.target = '_blank';
                srcLink.rel = 'noopener noreferrer';
                srcLink.textContent = 'View source on GitHub';
                p.appendChild(srcLink);
            }
            contentEl.appendChild(p);
        });
};

/* Notice banner dismissal */
(function() {
    var banner = document.querySelector('.notice-banner');
    if (!banner) return;
    var dismiss = function() { banner.remove(); };
    banner.addEventListener('click', dismiss);
    banner.addEventListener('keydown', function(event) {
        if (event.key === 'Enter' || event.key === ' ') {
            event.preventDefault();
            dismiss();
        }
    });
})();

/* OpenScientist integration */
(function() {
    'use strict';

    var OS_CONFIG = window.OS_CONFIG;
    if (!OS_CONFIG) return;

    // --- DOM refs ---
    var questionInput = document.getElementById('os-question');
    var submitBtn = document.getElementById('os-submit-btn');
    var progressEl = document.getElementById('os-progress');
    var progressText = document.getElementById('os-progress-text');
    var errorEl = document.getElementById('os-error');
    var resultsEl = document.getElementById('os-results');
    var resultsMeta = document.getElementById('os-results-meta');
    var reportContent = document.getElementById('os-report-content');
    if (!questionInput || !submitBtn) return;

    // --- State ---
    var pollTimer = null;
    var pollStartTime = null;
    var currentJobId = null;
    var currentViewUrl = null;

    // --- Helpers ---

    function cacheKey(questionHash) {
        return 'os:v1:' + OS_CONFIG.slug + ':' + OS_CONFIG.yamlRevision + ':' + questionHash;
    }

    async function hashQuestion(q) {
        var data = new TextEncoder().encode(q.trim());
        var buf = await crypto.subtle.digest('SHA-256', data);
        var arr = Array.from(new Uint8Array(buf));
        return arr.map(function(b) { return b.toString(16).padStart(2, '0'); }).join('').slice(0, 8);
    }

    function getNextPollDelay(elapsedMs) {
        if (elapsedMs < 120000) return 15000;   // first 2min: every 15s
        if (elapsedMs < 600000) return 30000;    // 2-10min: every 30s
        return 60000;                             // 10min+: every 60s
    }

    function formatElapsed(ms) {
        var s = Math.floor(ms / 1000);
        var m = Math.floor(s / 60);
        var rem = s % 60;
        return m > 0 ? m + 'm ' + rem + 's' : rem + 's';
    }

    function showProgress(msg) {
        progressEl.classList.add('show');
        progressText.textContent = msg;
        errorEl.classList.remove('show');
    }

    function hideProgress() {
        progressEl.classList.remove('show');
    }

    function showError(msg) {
        errorEl.textContent = msg;
        errorEl.classList.add('show');
        hideProgress();
        submitBtn.disabled = false;
        questionInput.disabled = false;
    }

    function renderMarkdown(md) {
        if (typeof marked !== 'undefined' && typeof DOMPurify !== 'undefined') {
            return DOMPurify.sanitize(marked.parse(md));
        }
        // Fallback: escaped text in a <pre>
        var div = document.createElement('div');
        div.textContent = md;
        return '<pre>' + div.innerHTML + '</pre>';
    }

    function showReport(md, question, viewUrl) {
        reportContent.innerHTML = renderMarkdown(md);
        // Fix external links
        reportContent.querySelectorAll('a[href^="http"]').forEach(function(a) {
            a.setAttribute('target', '_blank');
            a.setAttribute('rel', 'noopener noreferrer');
        });
        var metaHtml = '<strong>Question:</strong> ' + escapeHtml(question);
        resultsMeta.innerHTML = metaHtml;
        resultsEl.style.display = 'block';
        resultsEl.dataset.hasReport = 'true';
        // Auto-expand the report body so it's visible immediately
        var reportBody = resultsEl.querySelector('.report-body');
        if (reportBody && !reportBody.classList.contains('show')) {
            reportBody.classList.add('show');
            var indicator = resultsEl.querySelector('.toggle-indicator');
            if (indicator) indicator.textContent = '\u25be';
        }
    }

    function escapeHtml(str) {
        var div = document.createElement('div');
        div.textContent = str;
        return div.innerHTML;
    }

    // --- Cache ---

    async function saveCache(question, data) {
        var qHash = await hashQuestion(question);
        var key = cacheKey(qHash);
        try {
            localStorage.setItem(key, JSON.stringify(data));
        } catch (e) {
            // localStorage full or unavailable — ignore
        }
    }

    function findCachedEntries() {
        var prefix = 'os:v1:' + OS_CONFIG.slug + ':' + OS_CONFIG.yamlRevision + ':';
        var entries = [];
        for (var i = 0; i < localStorage.length; i++) {
            var key = localStorage.key(i);
            if (key && key.startsWith(prefix)) {
                try {
                    entries.push(JSON.parse(localStorage.getItem(key)));
                } catch (e) { /* skip corrupt entries */ }
            }
        }
        // Clean stale entries (different yamlRevision)
        var stalePrefix = 'os:v1:' + OS_CONFIG.slug + ':';
        for (var j = localStorage.length - 1; j >= 0; j--) {
            var k = localStorage.key(j);
            if (k && k.startsWith(stalePrefix) && !k.startsWith(prefix)) {
                localStorage.removeItem(k);
            }
        }
        return entries;
    }

    // --- API calls ---

    async function submitJob(question) {
        var resp = await fetch(OS_CONFIG.proxyUrl + '/api/jobs', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                disease_slug: OS_CONFIG.slug,
                disease_name: OS_CONFIG.diseaseName,
                mondo_id: OS_CONFIG.mondoId,
                question: question,
            }),
        });

        var data = await resp.json();

        if (resp.status === 409 && data.existing_job_id) {
            // Job already running for this disease — resume polling
            return { job_id: data.existing_job_id, view_url: null, resumed: true };
        }

        if (!resp.ok) {
            throw new Error(data.error || 'Submission failed (HTTP ' + resp.status + ')');
        }

        return { job_id: data.job_id, view_url: data.view_url, resumed: false };
    }

    async function checkStatus(jobId) {
        var resp = await fetch(OS_CONFIG.proxyUrl + '/api/jobs/' + jobId + '/status');
        if (!resp.ok) {
            throw new Error('Status check failed (HTTP ' + resp.status + ')');
        }
        return resp.json();
    }

    async function fetchReport(jobId) {
        var resp = await fetch(OS_CONFIG.proxyUrl + '/api/jobs/' + jobId + '/report');
        if (!resp.ok) {
            throw new Error('Report fetch failed (HTTP ' + resp.status + ')');
        }
        var ct = resp.headers.get('content-type') || '';
        if (ct.includes('json')) {
            // External fallback
            var data = await resp.json();
            if (data.kind === 'external') {
                return { markdown: null, viewUrl: data.view_url };
            }
        }
        return { markdown: await resp.text(), viewUrl: null };
    }

    async function cancelJob(jobId) {
        try {
            await fetch(OS_CONFIG.proxyUrl + '/api/jobs/' + jobId + '/cancel', {
                method: 'POST',
            });
        } catch (e) {
            // Best-effort
        }
    }

    // --- Polling ---

    function startPolling(jobId, viewUrl, question) {
        currentJobId = jobId;
        currentViewUrl = viewUrl;
        pollStartTime = Date.now();

        submitBtn.disabled = true;
        questionInput.disabled = true;
        showProgress('Submitting to OpenScientist...');

        schedulePoll(jobId, question);
    }

    function schedulePoll(jobId, question) {
        var elapsed = Date.now() - pollStartTime;
        var delay = getNextPollDelay(elapsed);
        pollTimer = setTimeout(function() { doPoll(jobId, question); }, delay);
    }

    async function doPoll(jobId, question) {
        var elapsed = Date.now() - pollStartTime;
        try {
            var status = await checkStatus(jobId);
            var elapsedStr = formatElapsed(elapsed);

            if (status.status === 'completed') {
                showProgress('Fetching report...');
                var report = await fetchReport(jobId);
                hideProgress();
                submitBtn.disabled = false;
                questionInput.disabled = false;

                if (report.markdown) {
                    showReport(report.markdown, question, currentViewUrl);
                    await saveCache(question, {
                        jobId: jobId,
                        viewUrl: currentViewUrl,
                        status: 'completed',
                        question: question,
                        markdown: report.markdown,
                        startedAt: new Date(pollStartTime).toISOString(),
                        completedAt: new Date().toISOString(),
                    });
                } else {
                    // External report — show link
                    var url = report.viewUrl || currentViewUrl;
                    showReport(
                        'The report is available on OpenScientist. [View report](' + url + ')',
                        question, url
                    );
                }
                currentJobId = null;
                return;
            }

            if (status.status === 'failed') {
                showError('Research failed: ' + (status.error_message || 'Unknown error'));
                currentJobId = null;
                return;
            }

            if (status.status === 'cancelled') {
                showError('Research was cancelled.');
                currentJobId = null;
                return;
            }

            // Still in progress
            var iterInfo = '';
            if (status.current_iteration && status.max_iterations) {
                iterInfo = 'Iteration ' + status.current_iteration + '/' + status.max_iterations + ' \u2014 ';
            }
            showProgress(iterInfo + 'Running for ' + elapsedStr + '. You can close this page and come back later.');

            await saveCache(question, {
                jobId: jobId,
                viewUrl: currentViewUrl,
                status: 'in_progress',
                question: question,
                markdown: null,
                startedAt: new Date(pollStartTime).toISOString(),
                completedAt: null,
            });

            schedulePoll(jobId, question);
        } catch (err) {
            showProgress('Check failed (' + err.message + '). Retrying...');
            schedulePoll(jobId, question);
        }
    }

    function stopPolling() {
        if (pollTimer) {
            clearTimeout(pollTimer);
            pollTimer = null;
        }
        currentJobId = null;
        hideProgress();
        submitBtn.disabled = false;
        questionInput.disabled = false;
    }

    // --- Tab visibility ---
    var wasPolling = false;
    document.addEventListener('visibilitychange', function() {
        if (document.hidden) {
            if (pollTimer) {
                clearTimeout(pollTimer);
                pollTimer = null;
                wasPolling = true;
            }
        } else if (wasPolling && currentJobId) {
            wasPolling = false;
            var question = questionInput.value.trim();
            doPoll(currentJobId, question);
        }
    });

    // --- Public functions (called from onclick) ---

    window.toggleOpenScientist = function() {
        var panel = document.getElementById('os-panel');
        var results = document.getElementById('os-results');
        var isShowing = panel.classList.contains('show');
        if (isShowing) {
            // Hide both
            panel.classList.remove('show');
            if (results.style.display === 'block') {
                results.style.display = 'none';
                results.dataset.wasVisible = 'true';
            }
        } else {
            // Show panel, and restore results if they were visible
            panel.classList.add('show');
            if (results.dataset.wasVisible === 'true' || results.dataset.hasReport === 'true') {
                results.style.display = 'block';
            }
        }
    };

    window.osSubmit = async function() {
        var question = questionInput.value.trim();
        if (!question) {
            showError('Please enter a question.');
            return;
        }
        if (question.length > 1000) {
            showError('Question must be 1000 characters or fewer.');
            return;
        }

        errorEl.classList.remove('show');
        showProgress('Submitting...');
        submitBtn.disabled = true;
        questionInput.disabled = true;

        try {
            var result = await submitJob(question);
            startPolling(result.job_id, result.view_url, question);
        } catch (err) {
            showError(err.message);
        }
    };

    window.osCancelResearch = async function() {
        if (currentJobId) {
            await cancelJob(currentJobId);
        }
        stopPolling();
    };

    // --- Enter key support ---
    questionInput.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' && !submitBtn.disabled) {
            window.osSubmit();
        }
    });

    // --- Restore from cache on page load ---
    (function restoreFromCache() {
        var entries = findCachedEntries();
        if (entries.length === 0) return;

        // Show the most recent entry
        var latest = entries.sort(function(a, b) {
            return (b.startedAt || '').localeCompare(a.startedAt || '');
        })[0];

        if (!latest) return;

        if (latest.status === 'completed' && latest.markdown) {
            showReport(latest.markdown, latest.question, latest.viewUrl);
        } else if (latest.status === 'in_progress' && latest.jobId) {
            // Resume polling
            questionInput.value = latest.question || '';
            document.getElementById('os-panel').classList.add('show');
            currentViewUrl = latest.viewUrl;
            pollStartTime = latest.startedAt ? new Date(latest.startedAt).getTime() : Date.now();
            currentJobId = latest.jobId;
            submitBtn.disabled = true;
            questionInput.disabled = true;
            showProgress('Resuming...');
            doPoll(latest.jobId, latest.question);
        }
    })();
})();

/* Ontology pill tooltips (issue #8355). Showing and hiding is pure CSS
   (:hover / :focus-within); this only adds the dismissal WCAG 2.1 SC 1.4.13
   requires of hover-or-focus content -- Escape must hide it without moving
   the pointer or the focus. The tooltip returns the next time that pill is
   hovered or focused, so nothing is permanently lost. */
(function () {
    var PILL = '.tag, .phenotype-id, .subtype-gene-tag, .model-detail-value';

    document.addEventListener('keydown', function (event) {
        if (event.key !== 'Escape') { return; }
        var showing = document.querySelectorAll(
            '*:hover > .pill-tip:not([hidden]), *:focus-within > .pill-tip:not([hidden])'
        );
        if (!showing.length) { return; }
        Array.prototype.forEach.call(showing, function (tip) { tip.hidden = true; });
    });

    /* Keep the tooltip inside the viewport. A pill near either edge would
       otherwise push its tooltip off-screen, and CSS cannot measure. The
       element is measured while forced visible-but-transparent, so this does
       not depend on :hover having been applied before the event fires. */
    function place(pill) {
        var tip = pill.querySelector(':scope > .pill-tip');
        if (!tip) { return; }
        tip.style.transform = '';
        var wasHidden = getComputedStyle(tip).display === 'none';
        if (wasHidden) {
            tip.style.visibility = 'hidden';
            tip.style.display = 'block';
        }
        var box = tip.getBoundingClientRect();
        var width = document.documentElement.clientWidth;
        var shift = 0;
        if (box.right > width - 8) { shift = (width - 8) - box.right; }
        if (box.left + shift < 8) { shift = 8 - box.left; }
        if (wasHidden) {
            tip.style.display = '';
            tip.style.visibility = '';
        }
        if (shift) { tip.style.transform = 'translateX(' + Math.round(shift) + 'px)'; }
    }
    ['mouseover', 'focusin'].forEach(function (type) {
        document.addEventListener(type, function (event) {
            if (!event.target || !event.target.closest) { return; }
            var pill = event.target.closest(PILL);
            if (pill) { place(pill); }
        }, true);
    });

    /* Re-arm once the pointer or focus actually leaves the pill -- not on
       every move between its children, which would undo the dismissal while
       the user is still on it. */
    ['mouseout', 'focusout'].forEach(function (type) {
        document.addEventListener(type, function (event) {
            var target = event.target;
            if (!target || !target.closest) { return; }
            var pill = target.closest(PILL);
            if (!pill) { return; }
            if (event.relatedTarget && pill.contains(event.relatedTarget)) { return; }
            Array.prototype.forEach.call(
                pill.querySelectorAll('.pill-tip[hidden]'),
                function (tip) { tip.hidden = false; }
            );
        }, true);
    });
})();