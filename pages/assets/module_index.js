(() => {
    const search = document.getElementById('module-search');
    const filter = document.getElementById('collection-filter');
    // Absent when no rendered module carries a category.
    const categoryFilter = document.getElementById('category-filter');
    const rows = [...document.querySelectorAll('[data-module-row]')];
    const count = document.getElementById('result-count');
    const empty = document.getElementById('empty-state');
    const update = () => {
        const query = search.value.trim().toLocaleLowerCase();
        const selected = filter.value;
        const selectedCategory = categoryFilter ? categoryFilter.value : '';
        let visible = 0;
        rows.forEach((row) => {
            const collections = row.dataset.collections ? row.dataset.collections.split('|||') : [];
            const collectionMatch = !selected || (selected === '__unclassified__' ? collections.length === 0 : collections.includes(selected));
            const categories = row.dataset.categories ? row.dataset.categories.split('|||') : [];
            const categoryMatch = !selectedCategory || (selectedCategory === '__uncategorized__' ? categories.length === 0 : categories.includes(selectedCategory));
            const searchMatch = !query || row.dataset.search.toLocaleLowerCase().includes(query);
            row.hidden = !(collectionMatch && categoryMatch && searchMatch);
            if (!row.hidden) visible += 1;
        });
        count.textContent = `${visible} module${visible === 1 ? '' : 's'}`;
        empty.style.display = visible ? 'none' : 'block';
    };
    search.addEventListener('input', update);
    filter.addEventListener('change', update);
    if (categoryFilter) categoryFilter.addEventListener('change', update);
})();