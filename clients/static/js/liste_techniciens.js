document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('search-input');
    const specialiteFilter = document.getElementById('specialite-filter');
    const villeFilter = document.getElementById('ville-filter');
    const technicienCards = document.querySelectorAll('.technicien-card');

    function filterTechniciens() {
        const searchValue = searchInput.value.toLowerCase();
        const specialiteValue = specialiteFilter.value;
        const villeValue = villeFilter.value;

        technicienCards.forEach(card => {
            const nom = card.querySelector('h2').textContent.toLowerCase();
            const specialite = card.querySelector('p:nth-child(3)').textContent.toLowerCase();
            const ville = card.querySelector('p:nth-child(4)').textContent.toLowerCase();

            const matchesSearch = nom.includes(searchValue) || specialite.includes(searchValue) || ville.includes(searchValue);
            const matchesSpecialite = !specialiteValue || specialite.includes(specialiteValue.toLowerCase());
            const matchesVille = !villeValue || ville.includes(villeValue.toLowerCase());

            card.style.display = matchesSearch && matchesSpecialite && matchesVille ? '' : 'none';
        });
    }

    searchInput.addEventListener('input', filterTechniciens);
    specialiteFilter.addEventListener('change', filterTechniciens);
    villeFilter.addEventListener('change', filterTechniciens);
});