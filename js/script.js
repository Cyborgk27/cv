/* ==========================================================================
   CV INTERACTIVO — DESCARGA DEL PDF Y FILTRO DE EXPERIENCIA
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
    initPdfLinks();
    initJobFilter();
});

/* Al abrir index.html con file:// los navegadores ignoran `download`.
   En ese caso abrimos el PDF en otra pestaña para que la acción sea visible. */
function initPdfLinks() {
    if (window.location.protocol !== 'file:') return;

    document.querySelectorAll('a[href$=".pdf"]').forEach(link => {
        link.setAttribute('target', '_blank');
        link.setAttribute('rel', 'noopener');
    });
}

function initJobFilter() {
    const buttons = Array.from(document.querySelectorAll('.filter-btn'));
    const blocks = Array.from(document.querySelectorAll('.company-block'));
    const status = document.querySelector('.filter-status');

    if (!buttons.length || !blocks.length) return;

    const applyFilter = filter => {
        let visiblePositions = 0;
        let totalPositions = 0;

        blocks.forEach(block => {
            const positions = Array.from(block.querySelectorAll('.position'));
            let visible = 0;

            positions.forEach(position => {
                totalPositions += 1;
                const tech = (position.dataset.tech || '').toLowerCase();
                const matches = filter === 'all' || tech.includes(filter);

                position.classList.toggle('is-hidden', !matches);
                if (matches) visible += 1;
            });

            visiblePositions += visible;
            block.classList.toggle('is-hidden', visible === 0);
        });

        if (!status) return;
        status.textContent =
            filter === 'all'
                ? 'Mostrando toda la experiencia.'
                : `${visiblePositions} de ${totalPositions} posiciones coinciden con el filtro.`;
    };

    buttons.forEach(button => {
        button.addEventListener('click', () => {
            buttons.forEach(other => {
                other.classList.remove('is-active');
                other.setAttribute('aria-pressed', 'false');
            });

            button.classList.add('is-active');
            button.setAttribute('aria-pressed', 'true');
            applyFilter(button.dataset.filter);
        });
    });

    applyFilter('all');
}
