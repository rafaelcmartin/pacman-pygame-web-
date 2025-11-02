
# Pac-Style (Python/Pygame) — inspirado no PAC-MAN (1980)

**Como rodar local (Windows/macOS/Linux)**

```bash
python -m venv .venv
# Ative a venv:
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install pygame
python game/main.py
```

**Controles**
- Setas/WASD para mover
- Fechar janela para sair

**Estrutura**
- `game/data/level_map.txt`: layout do labirinto (ASCII)
- `game/data/config.json`: tempos/velocidades/pontuações
- Código modular em `game/*.py`

---

## Exportar para Web (link no navegador) usando **pygbag**

1) Instale o exportador:
```bash
pip install pygbag
```

2) Gere o build web (WASM):
```bash
python -m pygbag --build game
```
Isso criará `build/web/` com `index.html` e assets prontos.

3) **Servir localmente** (teste no navegador):
```bash
python -m http.server -d build/web 8080
```
Abra: http://localhost:8080

4) **Publicar um link** (GitHub Pages/Netlify/Itch):
- Suba a pasta `build/web` para um repositório e habilite **GitHub Pages** (branch `gh-pages` ou `/docs`).
- Ou arraste `build/web` para **Netlify** e pegue a URL pública.
- Ou envie para **itch.io** como jogo HTML5.

Pronto! Você terá um **link público** para jogar no navegador.

> Observação: este projeto inclui um `index.web.template.html` simples em `web/` como referência, mas o HTML final é gerado pelo `pygbag` na etapa de build.

---

## Licença e direitos
Sprites/sons são **originais** (gerados em runtime) para evitar violações. Este projeto replica a **jogabilidade** do arcade, mas não utiliza material protegido.
