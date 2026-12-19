/* Shared client-side behavior for DisMech grouping pages. */
/* Lazy-load <details data-yaml-url="..."> source YAML panels on expand. */
(function () {
    function fetchText(url) {
        return fetch(url).then(function (resp) {
            if (!resp.ok) {
                throw new Error('HTTP ' + resp.status);
            }
            return resp.text();
        });
    }

    function loadDetailsYaml(details) {
        if (!details.open || details.dataset.loaded === 'true' || details.dataset.loading === 'true') {
            return;
        }
        var preview = details.querySelector('pre');
        var primaryUrl = details.dataset.yamlUrl;
        var fallbackUrl = details.dataset.yamlFallbackUrl;
        var sourceUrl = details.dataset.sourceUrl;
        if (!preview || !primaryUrl) {
            details.dataset.loaded = 'true';
            return;
        }
        details.dataset.loading = 'true';
        preview.textContent = 'Loading source YAML\u2026';

        fetchText(primaryUrl)
            .catch(function () {
                if (fallbackUrl) {
                    return fetchText(fallbackUrl);
                }
                throw new Error('YAML unavailable');
            })
            .then(function (text) {
                preview.textContent = text;
                details.dataset.loaded = 'true';
                details.dataset.loading = 'false';
            })
            .catch(function () {
                details.dataset.loading = 'false';
                preview.textContent = '';
                preview.appendChild(document.createTextNode('Could not load source YAML inline. '));
                if (sourceUrl) {
                    var link = document.createElement('a');
                    link.href = sourceUrl;
                    link.target = '_blank';
                    link.rel = 'noopener noreferrer';
                    link.textContent = 'View source YAML on GitHub';
                    preview.appendChild(link);
                }
            });
    }

    document.querySelectorAll('details[data-yaml-url]').forEach(function (details) {
        details.addEventListener('toggle', function () { loadDetailsYaml(details); });
        if (details.open) { loadDetailsYaml(details); }
    });
})();