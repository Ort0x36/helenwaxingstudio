# Site do Helen Waxing Studio (prévia)

- Gerar: `python3 assets-src/build.py` (dentro de `site/`). Imagem do link: `python3 assets-src/make_og.py`.
- WhatsApp: `WHATSAPP_NUMBER` no fim de `assets-src/index.src.html`, hoje vazio (prévia). Quando a Helen autorizar: `"353899478495"`.
- Logo: redesenhado em vetor a partir do bordado do uniforme e da parede do estúdio; caminhos em `assets-src/logo.json`, montado em `build.py`.
- Cardápio do planner: objetos `A`, `PK` e `AREAS` no JS, com os preços do Fresha de 30/11/2026.
- Regras do planner (`estado()`): raspou = pronta 14 dias depois, melhores dias 16 a 24; cera = pronta 21 dias depois, melhores 28 a 35; com data marcada, melhores dias até a véspera.
- Fotos (só na prévia): `helen.jpg` e `cera.jpg` do Fresha do estúdio; `parede.jpg` e `cerejeira.jpg` recortadas de reels do @helenwaxingstudio (sem pessoas).
- Testes: `?t=HH:MM&d=N` simula o horário (N = 0 segunda a 6 domingo); `?lang=pt` abre em português.
