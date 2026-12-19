// A gooey menu for a <select>: the options pull out of the chip as one liquid strand and part into glass pills.
// The native select stays in the page, hidden, and keeps the value, so code reading `select.value` or listening
// for `change` works unchanged.

const SVG = 'http://www.w3.org/2000/svg';

function gooFilter() {
  if (document.getElementById('select-goo')) return;
  const svg = document.createElementNS(SVG, 'svg');
  svg.setAttribute('aria-hidden', 'true');
  svg.style.cssText = 'position:absolute;width:0;height:0';
  svg.innerHTML = '<filter id="select-goo" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceGraphic" stdDeviation="6" result="b"/>'
    + '<feColorMatrix in="b" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 18 -7"/></filter>';
  document.body.append(svg);
}

const el = (tag, className) => Object.assign(document.createElement(tag), { className });

/** Replaces `select`'s popup with a gooey glass menu that opens above `anchor` (the chip that holds the select). */
export function mountGooSelect(select, anchor) {
  gooFilter();
  const host = anchor.parentElement;
  const button = el('button', 'goo-select-button');
  button.type = 'button';
  button.setAttribute('aria-haspopup', 'listbox');
  button.setAttribute('aria-expanded', 'false');
  const menu = el('div', 'goo-select');
  const goo = el('div', 'goo-select-goo');
  const list = el('div', 'goo-select-list');
  list.setAttribute('role', 'listbox');
  list.id = `${select.id}-listbox`;
  button.setAttribute('aria-controls', list.id);
  menu.append(goo, list);
  host.append(menu);
  select.classList.add('visually-hidden');
  select.tabIndex = -1;
  select.setAttribute('aria-hidden', 'true');
  anchor.append(button);

  const options = [...select.options].map((option, index) => {
    const pill = el('button', 'goo-select-option');
    pill.type = 'button';
    pill.setAttribute('role', 'option');
    pill.dataset.value = option.value;
    const blob = el('span', 'goo-select-blob');
    // Index from the bottom: the option nearest the chip travels least.
    for (const node of [pill, blob]) node.style.setProperty('--k', select.options.length - 1 - index);
    list.append(pill);
    goo.append(blob);
    return { option, pill, blob };
  });

  function render() {
    const label = select.closest('label')?.querySelector('.visually-hidden')?.textContent || '';
    button.textContent = select.selectedOptions[0]?.textContent || '';
    button.setAttribute('aria-label', `${label}: ${button.textContent}`);
    list.setAttribute('aria-label', label);
    for (const { option, pill } of options) {
      pill.textContent = option.textContent;
      pill.setAttribute('aria-selected', String(option.selected));
    }
  }

  // The goo blobs take each pill's width, so the strand has the same outline as the glass on top of it.
  function size() {
    for (const { pill, blob } of options) blob.style.width = `${pill.offsetWidth}px`;
  }

  const isOpen = () => menu.classList.contains('open');
  function open() {
    if (isOpen()) return;
    render();
    menu.classList.add('open');
    button.setAttribute('aria-expanded', 'true');
    size();
    (options.find(o => o.option.selected) || options[0]).pill.focus({ preventScroll: true });
  }
  function close(focus = true) {
    if (!isOpen()) return;
    menu.classList.remove('open');
    button.setAttribute('aria-expanded', 'false');
    if (focus) button.focus({ preventScroll: true });
  }
  function choose(value) {
    if (select.value !== value) {
      select.value = value;
      select.dispatchEvent(new Event('change', { bubbles: true }));
    }
    render();
    close();
  }

  button.addEventListener('click', () => (isOpen() ? close() : open()));
  // A click on the chip's padding would otherwise go to the hidden select through the label.
  anchor.addEventListener('click', event => { if (event.target === anchor) { event.preventDefault(); isOpen() ? close() : open(); } });
  button.addEventListener('keydown', event => {
    if (['ArrowUp', 'ArrowDown'].includes(event.key)) { event.preventDefault(); open(); }
  });
  list.addEventListener('click', event => {
    const pill = event.target.closest('.goo-select-option');
    if (pill) choose(pill.dataset.value);
  });
  list.addEventListener('keydown', event => {
    const pills = options.map(o => o.pill);
    const at = pills.indexOf(document.activeElement);
    if (event.key === 'Escape') { event.preventDefault(); event.stopPropagation(); close(); }
    else if (event.key === 'Tab') close(false);
    else if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
      event.preventDefault();
      const next = (at + (event.key === 'ArrowDown' ? 1 : -1) + pills.length) % pills.length;
      pills[next].focus({ preventScroll: true });
    } else if (event.key === 'Home' || event.key === 'End') {
      event.preventDefault();
      pills[event.key === 'Home' ? 0 : pills.length - 1].focus({ preventScroll: true });
    }
  });
  document.addEventListener('pointerdown', event => {
    if (isOpen() && !menu.contains(event.target) && !button.contains(event.target)) close(false);
  });
  select.addEventListener('change', render);
  // The language switch rewrites the option labels first; read them on the next frame.
  document.addEventListener('langchange', () => requestAnimationFrame(() => { render(); if (isOpen()) size(); }));
  render();
  return { open, close };
}
