html = open('C:/Cristina Naramoto/Personal/Master AI/MAI 510 Deep Learning (2f - 4f) - Rodolfo Capdeville/Module 2 Assignment 1/HAS_Workflow_Wireframe.html', 'r', encoding='utf-8').read()

# Add interactive JavaScript before </body>
script = '''
<script>
  let message = '';
  let startTime = Date.now();

  setInterval(() => {
    const elapsed = Math.floor((Date.now() - startTime) / 1000);
    const h = String(Math.floor(elapsed / 3600)).padStart(2, '0');
    const m = String(Math.floor((elapsed % 3600) / 60)).padStart(2, '0');
    const s = String(elapsed % 60).padStart(2, '0');
    const el = document.getElementById('session-time');
    if (el) el.textContent = h + ':' + m + ':' + s;
  }, 1000);

  function updateDisplay() {
    const display = document.getElementById('text-display');
    if (display) {
      display.innerHTML = message + '<span class="cursor"></span>';
      const wc = document.getElementById('word-count');
      if (wc) wc.textContent = message.trim() ? message.trim().split(/\s+/).length : 0;
    }
  }

  function typeKey(key) {
    if (key === '123') return;
    message += key;
    updateDisplay();
  }

  function deleteKey() {
    message = message.slice(0, -1);
    updateDisplay();
  }

  function clearText() {
    message = '';
    updateDisplay();
  }

  function speakText() {
    if (!message.trim()) { alert('Please type a message first!'); return; }
    if (!window.speechSynthesis) { alert('TTS not supported.'); return; }
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(message);
    utterance.lang = 'en-US';
    utterance.rate = 0.9;
    const btn = document.getElementById('speak-btn');
    const tts = document.getElementById('tts-status');
    utterance.onstart = () => {
      if (btn) btn.textContent = '🔊 Speaking...';
      if (tts) { tts.textContent = 'TTS: Speaking'; tts.style.background = '#22543d'; }
      const ls = document.getElementById('last-spoken');
      if (ls) ls.textContent = '"' + message + '"';
    };
    utterance.onend = () => {
      if (btn) btn.innerHTML = '<span class="action-icon">🔊</span> Speak Text';
      if (tts) { tts.textContent = 'TTS: Ready'; tts.style.background = ''; }
    };
    window.speechSynthesis.speak(utterance);
  }

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Backspace') { deleteKey(); e.preventDefault(); }
    else if (e.key === 'Enter') { speakText(); }
    else if (e.key.length === 1) { typeKey(e.key.toUpperCase()); }
  });

  // Make keys clickable
  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.key').forEach(key => {
      const letter = key.textContent.trim();
      key.style.cursor = 'pointer';
      key.addEventListener('click', () => {
        if (letter === 'SPACE') typeKey(' ');
        else if (letter === '⌫ DEL') deleteKey();
        else if (letter !== '123') typeKey(letter);
      });
    });
  });
</script>'''

# Add IDs to existing elements and speak button
html = html.replace(
    '<div class="text-display">',
    '<div class="text-display" id="text-display">'
).replace(
    'Hello, I need water please<span class="cursor"></span>',
    '<span class="cursor"></span>'
).replace(
    '<button class="action-btn speak"><span class="action-icon">🔊</span> Speak Text</button>',
    '<button class="action-btn speak" id="speak-btn" onclick="speakText()"><span class="action-icon">🔊</span> Speak Text</button>'
).replace(
    '<span class="status-pill info">TTS: Ready</span>',
    '<span class="status-pill info" id="tts-status">TTS: Ready</span>'
).replace(
    '<div class="bottom-info">Session: <span>00:12:47</span> &nbsp;|&nbsp; Words typed: <span>24</span> &nbsp;|&nbsp; Last spoken: <span>"Hello, I need water please"</span></div>',
    '<div class="bottom-info">Session: <span id="session-time">00:00:00</span> &nbsp;|&nbsp; Words typed: <span id="word-count">0</span> &nbsp;|&nbsp; Last spoken: <span id="last-spoken">-</span></div>'
).replace('</body>', script + '\n</body>')

open('index.html', 'w', encoding='utf-8').write(html)
print('OK! HAS system created!')
