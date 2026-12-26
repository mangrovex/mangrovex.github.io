document.querySelectorAll('.gallery').forEach(gallery => {
  const choices = gallery.querySelector('.choices');
  const figures = [...gallery.querySelectorAll('figure')];
  const buttons = figures.map(figure => {
    const button = document.createElement('button');
    button.textContent = figure.dataset.label;
    button.addEventListener('click', () => select(figure));
    choices.append(button);
    return button;
  });

  function select(current) {
    figures.forEach((figure, index) => {
      figure.hidden = figure !== current;
      buttons[index].setAttribute('aria-pressed', String(figure === current));
    });
  }

  select(figures[0]);
  choices.hidden = false;
});
