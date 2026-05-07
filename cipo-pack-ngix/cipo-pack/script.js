document.getElementById('notifyForm').addEventListener('submit', function(e) {
    e.preventDefault();
    const email = document.getElementById('email').value;
    
    if(email) {
        // Aquí podrías enviar el dato a un backend en el futuro
        console.log("Email registrado para notificación:", email);
        
        // Mostrar mensaje de éxito
        document.getElementById('message').classList.remove('hidden');
        this.reset();
        
        // Ocultar formulario tras unos segundos
        setTimeout(() => {
            this.style.display = 'none';
        }, 500);
    }
});