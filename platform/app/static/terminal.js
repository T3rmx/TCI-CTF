const termEl = document.getElementById("terminal");
const statusEl = document.getElementById("terminal-status");

const term = new Terminal({ cursorBlink: true, fontSize: 13 });
const fit = new FitAddon.FitAddon();
term.loadAddon(fit);
term.open(termEl);
fit.fit();

const proto = location.protocol === "https:" ? "wss://" : "ws://";
const ws = new WebSocket(`${proto}${location.host}/terminal/${window.CHALLENGE_ID}`);
statusEl.textContent = "Connecting\u2026";

ws.onopen = () => {
  statusEl.className = "status connected";
  statusEl.textContent = "Connected. Terminal ready.";
  term.focus();
};

ws.onclose = () => {
  statusEl.className = "status failed";
  statusEl.textContent = "Disconnected";
};

ws.onmessage = (e) => {
  if (e.data instanceof ArrayBuffer) {
    term.write(new Uint8Array(e.data));
  } else {
    term.write(e.data);
  }
};

term.onData((data) => {
  if (ws.readyState === WebSocket.OPEN) {
    ws.send(JSON.stringify({ type: "input", data }));
  }
});

term.onResize(({ cols, rows }) => {
  if (ws.readyState === WebSocket.OPEN) {
    ws.send(JSON.stringify({ type: "resize", cols, rows }));
  }
});
