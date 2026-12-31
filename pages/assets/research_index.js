(function () {
    const checkboxes = Array.from(document.querySelectorAll('.provider-filter-checkbox'));
    const cards = Array.from(document.querySelectorAll('.report-card'));
    const statusEl = document.getElementById('provider-filter-status');
    const clearBtn = document.getElementById('provider-filter-clear');
    const searchEl = document.getElementById('disorder-search');
    const noMatchesEl = document.getElementById('no-matches');

    if (!checkboxes.length || !cards.length || !statusEl || !clearBtn) {
        return;
    }

    const getSelected = () => checkboxes.filter((cb) => cb.checked).map((cb) => cb.value);

    const applyFilters = () => {
        const selected = getSelected();
        const query = (searchEl?.value || '').trim().toLowerCase();
        let visible = 0;

        for (const card of cards) {
            const keys = (card.dataset.providerKeys || '')
                .split(',')
                .map((x) => x.trim())
                .filter(Boolean);
            const name = card.dataset.name || '';

            const providerMatch = selected.length === 0 || selected.some((key) => keys.includes(key));
            const searchMatch = query === '' || name.includes(query);
            const matches = providerMatch && searchMatch;
            card.style.display = matches ? '' : 'none';
            if (matches) {
                visible += 1;
            }
        }

        if (noMatchesEl) {
            noMatchesEl.style.display = visible === 0 ? 'block' : 'none';
        }

        const parts = [];
        if (selected.length) {
            const selectedNames = checkboxes
                .filter((cb) => cb.checked)
                .map((cb) => cb.closest('label')?.textContent?.trim())
                .filter(Boolean)
                .join(', ');
            parts.push(`provider: ${selectedNames}`);
        }
        if (query) {
            parts.push(`name contains "${query}"`);
        }

        if (parts.length === 0) {
            statusEl.textContent = `Showing all disorders (${visible}).`;
        } else {
            statusEl.textContent = `Showing ${visible} disorder(s) matching ${parts.join('; ')}.`;
        }
    };

    for (const cb of checkboxes) {
        cb.addEventListener('change', applyFilters);
    }

    if (searchEl) {
        searchEl.addEventListener('input', applyFilters);
    }

    clearBtn.addEventListener('click', () => {
        for (const cb of checkboxes) {
            cb.checked = false;
        }
        if (searchEl) {
            searchEl.value = '';
        }
        applyFilters();
    });

    applyFilters();
})();