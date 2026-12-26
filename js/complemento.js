const contato = document.getElementById('contato');
const statusContato = document.getElementById('contato-status');

contato.addEventListener('submit', (event) => {
    event.preventDefault();
    contato.reset();
    statusContato.textContent = 'Simulação concluída. Os dados do formulário foram descartados.';
});
