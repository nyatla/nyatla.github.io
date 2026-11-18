const slides = [...document.querySelectorAll('.screen-slide')];
const controls = document.querySelector('.screen-controls');
const count = document.querySelector('#screen-count');
const previous = document.querySelector('#screen-prev');
const next = document.querySelector('#screen-next');

if (slides.length > 1 && controls && count && previous && next) {
  let current = 0;
  controls.hidden = false;

  function show(index) {
    current = (index + slides.length) % slides.length;
    slides.forEach((slide, position) => { slide.hidden = position !== current; });
    count.textContent = `${current + 1} / ${slides.length}`;
  }

  previous.addEventListener('click', () => show(current - 1));
  next.addEventListener('click', () => show(current + 1));
}
