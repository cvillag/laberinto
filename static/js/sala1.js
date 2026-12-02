const escena = document.querySelector('.escena');
const movimientoReducido = window.matchMedia('(prefers-reduced-motion: reduce)');
const tonosAntorcha = ['#c28a46', '#d9a64f', '#bd8145', '#e3b85e', '#cc9144'];
let tonoActual = 0;

// Un tono diferente cada medio segundo; el CSS suaviza el cambio.
window.setInterval(() => {
    if (!escena || document.hidden || movimientoReducido.matches) return;

    const salto = 1 + Math.floor(Math.random() * (tonosAntorcha.length - 1));
    tonoActual = (tonoActual + salto) % tonosAntorcha.length;
    escena.style.setProperty('--luz-antorcha', tonosAntorcha[tonoActual]);
}, 500);
