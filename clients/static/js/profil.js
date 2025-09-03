document.addEventListener('DOMContentLoaded', () => {
    const form = document.querySelector('form');
    form.addEventListener('submit', (e) => {
        // Add validation or additional logic if needed
        //je veux que l'alert s'affiche sous forme de modal qui dure 5 seconde et disparait
        

        alert('Profil mis à jour avec succès !');
    });
});