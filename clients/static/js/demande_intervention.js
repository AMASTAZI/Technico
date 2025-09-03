document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('demande-form');
    const modal = document.getElementById('confirmation-modal');
    const closeBtn = document.querySelector('.btn-close');

    form.addEventListener('submit', (e) => {
        e.preventDefault();
        // Simulate form submission (replace with actual AJAX call to Django)
        modal.style.display = 'flex';
        form.reset();
    });

    closeBtn.addEventListener('click', () => {
        modal.style.display = 'none';
    });
});