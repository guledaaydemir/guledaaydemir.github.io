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

## GitHub login for the morning push

The task pushes with the command-line `git` (macOS Keychain), not GitHub Desktop. Set it up once in Terminal:

1. GitHub → Settings → Developer settings → Personal access tokens → Fine-grained → Generate:
   only the `guledaaydemir.github.io` repository, permission **Contents: Read and write**, long expiry.
2. In Terminal: `cd ~/guledaaydemir.github.io && git push origin main` — username `guledaaydemir`,
   password = the token. Keychain stores it; later pushes (and the morning task) use it silently.

**TR:** Sabah görevi GitHub Desktop'ı değil, terminaldeki `git`'i kullanır. Yukarıdaki token'ı bir kez
oluşturup Terminal'den bir push yaptığında Keychain onu saklar. Token'ın süresi dolunca aynı adımı tekrarla.
