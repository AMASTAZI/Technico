
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('signup-form');
    const submitBtn = document.getElementById('submit-btn');
    const btnText = document.getElementById('btn-text');
    const btnLoading = document.getElementById('btn-loading');
    const successModal = document.getElementById('success-modal');
    const modalClose = document.getElementById('modal-close');
    const specialiteSelect = document.getElementById('specialite');
    const nouvelleSpecialiteGroup = document.getElementById('nouvelle_specialite_group');
    const password = document.getElementById('password');
    const confirmPassword = document.getElementById('confirm_password');

    // Show/hide nouvelle_specialite input based on specialite selection
    specialiteSelect.addEventListener('change', () => {
        if (specialiteSelect.value === 'Autre') {
            nouvelleSpecialiteGroup.classList.remove('hidden');
            document.getElementById('nouvelle_specialite').required = true;
        } else {
            nouvelleSpecialiteGroup.classList.add('hidden');
            document.getElementById('nouvelle_specialite').required = false;
        }
    });

    form.addEventListener('submit', (e) => {
        // Validate password matching
        if (password.value !== confirmPassword.value) {
            e.preventDefault();
            alert('Les mots de passe ne correspondent pas.');
            return;
        }
        // Show loading state
        btnText.classList.add('hidden');
        btnLoading.classList.remove('hidden');
        submitBtn.disabled = true;
    });

    // Show modal if URL parameter indicates success
    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.get('success') === 'true') {
        successModal.classList.remove('hidden');
    }

    modalClose.addEventListener('click', () => {
        successModal.classList.add('hidden');
        window.location.href = "{% url 'login' %}";
    });
});
