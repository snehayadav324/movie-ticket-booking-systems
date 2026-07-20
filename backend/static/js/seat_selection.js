// Simple seat selection client script

function createSeatMap(rows=6, cols=10) {
  const container = document.getElementById('seat-map');
  for (let r=0; r<rows; r++) {
    const rowDiv = document.createElement('div');
    rowDiv.className = 'seat-row';
    for (let c=1; c<=cols; c++) {
      const label = String.fromCharCode(65 + r) + c;
      const seat = document.createElement('div');
      seat.className = 'seat';
      seat.dataset.label = label;
      seat.innerText = label;
      if (booked && booked.includes(label)) seat.classList.add('booked');
      seat.addEventListener('click', () => {
        if (seat.classList.contains('booked')) return;
        seat.classList.toggle('selected');
      });
      rowDiv.appendChild(seat);
    }
    container.appendChild(rowDiv);
  }
}

window.addEventListener('DOMContentLoaded', () => {
  if (document.getElementById('seat-map')) createSeatMap();
  const btn = document.getElementById('proceed');
  if (btn) {
    btn.addEventListener('click', () => {
      const selected = Array.from(document.querySelectorAll('.seat.selected')).map(s=>s.dataset.label);
      if (!selected.length) { alert('Select seats'); return; }
      // Normally call lock endpoint and then proceed to checkout
      alert('Selected: ' + selected.join(', '));
    });
  }
});
