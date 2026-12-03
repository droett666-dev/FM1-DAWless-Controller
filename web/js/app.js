async function refresh() {
  const response = await fetch('/api/devices');
  if (!response.ok) throw Error('Geräte nicht verfügbar');
  const devices = await response.json();
  const root = document.querySelector('#devices');
  root.replaceChildren();
  for (const d of devices) {
    const section = document.createElement('section');
    const title = document.createElement('h2');
    title.textContent = d.device_id + ' / ' + d.firmware + ' — ' + (d.playing ? 'Playing' : 'Stopped');
    section.append(title);
    for (const action of ['start', 'stop']) {
      const button = document.createElement('button');
      button.textContent = action;
      button.onclick = async () => {
        try {
          const r = await fetch('/api/devices/' + encodeURIComponent(d.device_id) + '/transport/' + action, {method: 'POST'});
          if (!r.ok) throw Error('Befehl fehlgeschlagen');
          await refresh();
        } catch (e) { document.querySelector('#error').textContent = e.message; }
      };
      section.append(button);
    }
    root.append(section);
  }
}
refresh().catch(e => document.querySelector('#error').textContent = e.message);
