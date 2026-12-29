# Renováveis

O site https://renovaveis.net: as energias renováveis em Portugal explicadas a quem as quer usar. Painéis em casa e no prédio, baterias, aquecimento, tarifas de luz e gás, vento, água, geotermia, comunidades de energia, centrais e parques, com a lei e a fonte de cada facto. É um site do grupo d'[O Carro Elétrico](https://ocarroeletrico.com/).

O conhecimento vem do [Voltaria](https://github.com/CarregaErvilhas/voltaria) (submódulo em `voltaria/`), um conjunto de Agent Skills para assistentes de IA. Aqui é reescrito para pessoas, em português e em inglês.

## Instalar a skill no teu assistente

As instruções completas estão em https://renovaveis.net/instalar/. Em resumo:

- **Claude Code, pelo repositório, com todos os temas:** `/plugin marketplace add CarregaErvilhas/voltaria` e `/plugin install voltaria@voltaria`.
- **Claude, pelo diretório (versão mais pequena, sem todos os temas deste site):** [abre o plugin Voltaria](https://claude.ai/customize/plugins/id/b5ae0f0c-81d0-4792-9bc0-393ac59b067f%40anthropic-plugin-directory?via=directory) e adiciona-o à tua conta.
- **Outros agentes:** `npx skills add CarregaErvilhas/voltaria`.
- **ChatGPT, Claude e Grok, sem ficheiros:** o [ohmigo](https://ohmigo.renovaveis.net/), um servidor MCP do mesmo grupo, com os mesmos temas.

## Construir o site

```sh
git submodule update --init   # voltaria/ e brand/
scripts/build.py      # gera _site/
scripts/check.py      # o que o CI corre
```

Como funciona e como se reescrevem as páginas: [AGENTS.md](AGENTS.md). A voz do site: [agent/TOM.md](agent/TOM.md).

## Licença

- **Conteúdo** (`content/`, `agent/` e o resto do texto): [CC-BY-4.0](LICENSE). É uma adaptação do Voltaria, que tem a mesma licença.
- **Código** (`scripts/`, `.github/`, o HTML, CSS e JavaScript do `site/`): [MIT](LICENSE-CODE).

Podes usar, adaptar e redistribuir, incluindo para fins comerciais, desde que credites as duas origens e digas se alteraste:

> Conteúdo do Renováveis (https://renovaveis.net), adaptado do Voltaria (https://github.com/CarregaErvilhas/voltaria), CC-BY-4.0.

### O nome e a imagem ficam de fora

As licenças cobrem o conteúdo e o código, não a marca. Não estão licenciados o nome **Renováveis** como nome do site, o domínio, a mascote (o galo cata-vento branco com painéis solares, bateria e água), o ícone e as imagens feitas com eles (os ficheiros em `site/static/`). As mascotes, esta incluída, e a fonte vêm do [Brand](https://github.com/CarregaErvilhas/Brand), o kit do grupo (submódulo em `brand/`, com as suas licenças). Um fork precisa de nome e de imagem próprios.

A fonte Nunito tem a sua licença: [SIL OFL 1.1](https://renovaveis.net/fonts/OFL-Nunito.txt).

## Contribuir

Ver [CONTRIBUTING.md](CONTRIBUTING.md). Em resumo: erros de conteúdo corrigem-se no Voltaria; aqui, código, design e a voz do site. Cada commit assinado com `git commit -s` (DCO), sem CLA.
