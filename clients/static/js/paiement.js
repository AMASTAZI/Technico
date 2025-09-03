document.addEventListener('DOMContentLoaded', () => {
    const form = document.querySelector('form');
    form.addEventListener('submit', (e) => {
        e.preventDefault();
        // Simulate payment submission
        alert('Paiement soumis avec succès !');
        form.reset();
    });
});