# Pac-Style (Pygame → Web via pygbag) — GitHub Pages

Este repositório já está pronto para **construir** (pygbag) e **publicar** em **GitHub Pages** automaticamente.

## Como usar (passo a passo)

1. Crie um repositório novo no GitHub (ex.: `pacman-pygame-web`).
2. Baixe este ZIP e **suba todos os arquivos para a branch `main`** do repositório.
3. Vá em **Settings → Pages** e verifique se a `Build and deployment` está em **GitHub Actions**.
4. Acesse **Actions → Build & Deploy (pygbag → GitHub Pages)** e aguarde finalizar.
5. Quando concluir, o GitHub exibirá a URL do seu jogo (algo como: `https://seu-usuario.github.io/pacman-pygame-web/`).

> O fluxo (`.github/workflows/deploy.yml`) faz:
> - `pip install pygbag`
> - `python -m pygbag --build game` (gera `build/web`)
> - Publica `build/web` no GitHub Pages

## Rodar localmente (opcional)

```bash
python -m venv .venv
# Ative a venv (Windows) .venv\Scripts\activate
# Ative a venv (macOS/Linux) source .venv/bin/activate
pip install pygame
python game/main.py
```

## Estrutura

- `game/` — código completo do jogo em Pygame
- `.github/workflows/deploy.yml` — workflow de build e deploy
- `web/index.web.template.html` — apenas template informativo (o build final fica em `build/web` gerado pelo workflow)

Boa diversão!
