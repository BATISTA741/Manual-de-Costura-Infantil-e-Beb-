# Manual de Costura Infantil e Bebê — Página de Vendas

Página de vendas estática (HTML, CSS e JavaScript em um único `index.html`), responsiva e pensada para mobile.

## Estrutura

```
index.html              página completa
img/                    imagens em WebP
converter-para-webp.py  converte novas imagens para WebP com os nomes certos
```

## Imagens

A página procura estes arquivos em `img/`. Se algum não existir, aparece um placeholder no lugar.

| Arquivo | Onde aparece | Formato |
|---|---|---|
| `video/hero.mp4` + `img/hero-poster.webp` | vídeo do topo (sem som, em loop) | vertical, recortado em 4:5 na tela |
| `depoimento-1.webp` (e `-2`, `-3`… se adicionar) | carrossel de depoimentos | print de celular (9:20) |
| `pagina-1.webp` … `pagina-6.webp` | carrossel de páginas do manual | 2:3 |
| `bonus-1.webp`, `bonus-2.webp` | bônus | 1:1 |
| `mockup-oferta.webp` | seção de oferta | 3:2, fundo transparente |

Para converter novas imagens:

```
pip install pillow
python converter-para-webp.py pasta_com_suas_imagens
```

## Pendências

- Mais prints de clientes, se quiser (copie o bloco do depoimento 1 no `index.html`)
- `[@seuinstagram]` e `[seu nome]` na pergunta "Como sei que não é golpe?"

## Publicar no GitHub Pages

Settings → Pages → Branch: `main`, pasta `/ (root)` → Save.
