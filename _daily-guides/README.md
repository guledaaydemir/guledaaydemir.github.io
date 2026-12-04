# Daily guides automation

**TR özet:** Her sabah zamanlanmış bir Claude görevi, açık olan her uygulama için o uygulamanın rehber
bölümüne yeni bir rehber yazar. Rehberler tek bir ana uygulamayı anlatır; yerinde olduğunda 1-2 yardımcı
uygulamayı da simgesi ve gerçek ekran görüntüsüyle tanıtır. Konular gerçek arama verisinden seçilir;
sayfalar Google, Bing ve yapay zekâ asistanlarında (ChatGPT, Gemini, Claude, Perplexity) çıkacak şekilde
yazılır. Hepsi kontrol edilir, senin git kimliğinle (yapay zekâ imzası olmadan) commit'lenir, pushlanır ve
IndexNow ile Bing'e bildirilir. Bir uygulamayı durdurmak için `apps/<APP>.json` dosyasında `"enabled": false` yap.

- `PLAYBOOK.md`: rules, research, topic choice, run procedure, subagent brief (start here)
- `apps/<KEY>.json`: per-app facts summary, screenshots, seed questions, companions (schema: `APP-PROFILE.md`)
- `recipes/<KEY>.md`: how a guide is built and registered on that app's site
- `ledger.jsonl`: every guide the automation published (date, app, URLs, queries, companions)
- Tools: `xapp.py`, `suggest.py`, `inventory.py`, `check.py`, `ledger.py`, `hub.py`, `indexnow.py`,
  `prepare.sh`, `publish.sh`

The folder starts with `_`, so GitHub Pages (Jekyll) does not publish it. The task works in its own git
worktree (`.daily-guides-worktree/`, excluded from git), so unfinished edits in the main checkout are never
committed by it.
