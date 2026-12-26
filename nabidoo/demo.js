const get = id => document.getElementById(id);
const steps = [
  ['Café Sierra', 'En grano · 250 g · USD 8,50', 'Agregar al carrito →'],
  ['Tu carrito', 'Café Sierra · 250 g por bolsa', 'Simular despacho →'],
  ['Reparto asignado', 'Pedido 0042 · En reparto con Ana', 'Volver a empezar ↺'],
];
let step = 0;
let units = 1;

function render() {
  const [title, detail, action] = steps[step];
  get('step').textContent = step + 1;
  get('title').textContent = title;
  get('detail').textContent = detail;
  get('next').textContent = action;
  get('quantity').hidden = step === 2;
  get('summary').hidden = step !== 2;
  get('summary').textContent = units === 1 ? '1 bolsa' : units + ' bolsas';
  get('minus').disabled = units === 1;
  get('plus').disabled = units === 9;
  get('units').textContent = units;
  get('total').textContent = 'USD ' + (units * 8.5).toFixed(2).replace('.', ',');
}

get('plus').onclick = () => { units++; render(); };
get('minus').onclick = () => { units--; render(); };
get('next').onclick = () => {
  step = (step + 1) % steps.length;
  if (step === 0) units = 1;
  render();
};
