(function () {
    var q = document.getElementById('q');
    var pagesOnly = document.getElementById('pagesOnly');
    var summaryOnly = document.getElementById('summaryOnly');
    var rows = Array.prototype.slice.call(document.querySelectorAll('#genes tbody tr'));
    function apply() {
        var text = q.value.trim().toLowerCase();
        rows.forEach(function (row) {
            var show = (!text || row.dataset.text.indexOf(text) !== -1)
                && (!pagesOnly.checked || row.dataset.page === '1')
                && (!summaryOnly.checked || row.dataset.summary === '1');
            row.style.display = show ? '' : 'none';
        });
    }
    [q, pagesOnly, summaryOnly].forEach(function (el) { el.addEventListener('input', apply); });
})();