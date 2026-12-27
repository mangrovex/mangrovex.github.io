const byId = id => document.getElementById(id)
const records = [
  ['Ana López', 'Ecuador', 1987],
  ['Ana Lopez', 'Ecuador', 1993],
  ['Ana López', 'Perú', 1987]
]
const plain = value => value.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase()
const active = id => byId(id).getAttribute('aria-pressed') === 'true'
function render() {
  const hits = records.filter(([name, country, year]) =>
    plain(name) === plain(byId('contact').textContent) &&
    (!active('country') || country === byId('country').textContent) &&
    (!active('year') || year === Number(byId('year').textContent)))
  byId('total').textContent = hits.length === 1 ? '1 coincidencia' : hits.length + ' coincidencias'
  byId('list').replaceChildren(...hits.map(([name, country, year]) => {
    const li = document.createElement('li')
    const details = document.createElement('span')
    details.textContent = country + ' · ' + year
    li.append(name, details)
    return li
  }))
  byId('tip').textContent = hits.length === 1 ? 'Verifica un identificador antes de confirmar la identidad.' :
    'Añade ' + (active('year') ? 'el país' : 'el año de nacimiento') + ' para acotar la búsqueda.'
}
for (const id of ['country', 'year']) {
  byId(id).onclick = () => {
    byId(id).setAttribute('aria-pressed', String(!active(id)))
    render()
  }
}
render()
