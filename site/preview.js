// Keep every record readable as an ordinary section when scripting is unavailable.
const list = document.querySelector('.tabs');
const tabs = [...list.querySelectorAll('a')];
list.setAttribute('role', 'tablist');
list.setAttribute('aria-label', 'Sample project records');

function select(tab) {
  tabs.forEach(item => {
    const active = item === tab;
    item.setAttribute('aria-selected', String(active));
    item.tabIndex = active ? 0 : -1;
    document.getElementById(item.getAttribute('aria-controls')).hidden = !active;
  });
}

tabs.forEach((tab, i) => {
  const panel = document.getElementById(tab.hash.slice(1));
  panel.setAttribute('role', 'tabpanel');
  panel.tabIndex = 0;
  tab.setAttribute('role', 'tab');
  tab.setAttribute('aria-controls', panel.id);
  tab.addEventListener('click', event => {
    event.preventDefault();
    select(tab);
  });
  tab.addEventListener('keydown', event => {
    let index;
    if (event.key === 'ArrowRight') index = (i + 1) % tabs.length;
    if (event.key === 'ArrowLeft') index = (i + tabs.length - 1) % tabs.length;
    if (event.key === 'Home') index = 0;
    if (event.key === 'End') index = tabs.length - 1;
    if (index !== undefined) {
      event.preventDefault();
      select(tabs[index]);
      tabs[index].focus();
    }
  });
});

function selectLinkedRecord() {
  const linked = tabs.find(tab => tab.hash === location.hash);
  if (linked) select(linked);
}
select(tabs[0]);
selectLinkedRecord();
window.addEventListener('hashchange', selectLinkedRecord);
