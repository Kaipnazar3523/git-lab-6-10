// Комикс әлемі бойынша мұқабаларды іріктеу
const filters = document.querySelector('.filters');
const cards = document.querySelectorAll('#gallery .cover');
const buttons = filters.querySelectorAll('button');
filters.hidden = false;

for (const button of buttons) {
  button.addEventListener('click', () => {
    const world = button.dataset.filter;
    for (const option of buttons) {
      option.setAttribute('aria-pressed', String(option === button));
    }
    for (const card of cards) {
      card.hidden = world !== 'all' && card.dataset.world !== world;
    }
  });
}
