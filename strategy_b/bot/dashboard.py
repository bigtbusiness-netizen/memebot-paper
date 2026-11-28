"""Tiny stdlib dashboard: GET / (page) and GET /api/state (JSON). Binds to localhost only."""
from __future__ import annotations

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Meme Bot</title><style>
:root{--bg:#0d1117;--card:#161b22;--fg:#e6edf3;--mut:#8b949e;--g:#3fb950;--r:#f85149;--b:#30363d}
body{background:var(--bg);color:var(--fg);font:14px -apple-system,system-ui,sans-serif;margin:0;padding:16px}
h1{font-size:20px;margin:0 0 4px}.mut{color:var(--mut)}.g{color:var(--g)}.r{color:var(--r)}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin:14px 0}
.t{background:var(--card);border:1px solid var(--b);border-radius:8px;padding:10px}.t b{font-size:20px;display:block}
table{width:100%;border-collapse:collapse;background:var(--card);border-radius:8px;overflow:hidden;margin-bottom:16px}
td,th{padding:6px 8px;border-bottom:1px solid var(--b);text-align:left;white-space:nowrap}th{color:var(--mut);font-weight:500}
.wrap{overflow-x:auto}.log{font:12px ui-monospace,monospace;background:var(--card);border:1px solid var(--b);border-radius:8px;padding:10px;max-height:420px;overflow:auto}
a{color:#58a6ff}</style></head><body>
<h1>Meme Bot</h1><div class="mut" id="sub"></div>
<div class="tiles" id="tiles"></div>
<h3>Positions</h3><div class="wrap"><table id="pos"></table></div>
<h3>Decision log</h3><div class="log" id="log"></div>
<script>
const f=(x,d=4)=>x==null?'-':(+x).toFixed(d), cls=x=>x>0?'g':x<0?'r':'';
async function tick(){
 const s=await (await fetch('/api/state')).json(), st=s.stats;
 document.getElementById('sub').textContent=`${s.mode.toUpperCase()} mode · watching ${s.watching} · last cycle ${s.last_cycle?new Date(s.last_cycle*1000).toLocaleTimeString():'-'} · ${s.candidates} tokens scanned${s.halted?' · HALTED: '+s.halted:''}`;
 const T=[['Balance (SOL)',s.balance==null?'-':f(s.balance,3)],['Realized (SOL)',f(st.realized_sol)],['Today (SOL)',f(st.realized_today_sol)],['Open',s.open],['Closed',st.closed],['Win rate',st.win_rate==null?'-':st.win_rate+'%']];
 document.getElementById('tiles').innerHTML=T.map(([k,v])=>`<div class="t"><span class="mut">${k}</span><b class="${k.includes('SOL')&&k!='Balance (SOL)'?cls(+v):''}">${v}</b></div>`).join('');
 document.getElementById('pos').innerHTML='<tr><th>Token</th><th>Status</th><th>Score</th><th>Entry $</th><th>Now $</th><th>Gain</th><th>SOL in</th><th>SOL out</th><th>PnL</th><th>Reason</th></tr>'+
  s.positions.map(p=>{const g=(p.last_price_usd/p.entry_price_usd-1)*100, pnl=p.status=='closed'?p.sol_out-p.sol_in:null;
   return `<tr><td><a href="https://dexscreener.com/solana/${p.mint}" target="_blank">${p.symbol}</a></td><td>${p.status}${p.tp_hits?' TP'+p.tp_hits:''}</td><td>${p.signal_score??'-'}</td><td>${(+p.entry_price_usd).toPrecision(4)}</td><td>${(+p.last_price_usd).toPrecision(4)}</td><td class="${cls(g)}">${g.toFixed(1)}%</td><td>${f(p.sol_in,3)}</td><td>${f(p.sol_out,3)}</td><td class="${cls(pnl)}">${f(pnl)}</td><td class="mut">${p.exit_reason||p.signal||''}</td></tr>`}).join('');
 document.getElementById('log').innerHTML=s.events.map(e=>`<div><span class="mut">${new Date(e.ts*1000).toLocaleTimeString()}</span> <b class="${e.kind=='BUY'?'g':e.kind=='SELL'?'':e.kind=='ERROR'||e.kind=='HALT'?'r':'mut'}">${e.kind}</b> ${e.symbol||''} ${e.msg}</div>`).join('');
}
tick();setInterval(tick,5000);
</script></body></html>"""


def serve(port: int, state_fn):
    class H(BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            if self.path.startswith("/api/state"):
                body, ctype = json.dumps(state_fn(), default=str).encode(), "application/json"
            elif self.path in ("/", "/index.html"):
                body, ctype = PAGE.encode(), "text/html; charset=utf-8"
            else:
                self.send_response(404)
                self.end_headers()
                return
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *a):
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", port), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    print(f"[dashboard] http://localhost:{port}")
    return srv
