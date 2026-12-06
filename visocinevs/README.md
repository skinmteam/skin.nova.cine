# Visocinevs — Skin para Kodi 1.0.6

Skin independente com interface cinematográfica em azul, preto e branco e o símbolo VS fornecido para o projeto. O layout usa barra de navegação superior, destaque dinâmico e prateleiras horizontais de conteúdo.

## Compatibilidade e dependências

- Identificador: `skin.visocinevs`
- Versão: `1.0.6`
- Resolução padrão: 1920×1080 (16:9)
- Kodi Nexus 20: `xbmc.gui 5.16.0`
- Kodi Omega 21 e Piers 22: `xbmc.gui 5.17.0`
- TMDb para filmes: `metadata.themoviedb.org.python >= 3.3.0`
- TMDb para séries: `metadata.tvshows.themoviedb.org.python >= 1.7.14`

As duas dependências TMDb são os scrapers oficiais mantidos pela Team Kodi. A primeira busca metadados e artes de filmes; a segunda busca metadados e artes de séries, temporadas e episódios. Elas são dependências obrigatórias da Visocinevs 1.0.6.

**O repositório oficial de complementos do Kodi precisa estar habilitado.** Quando a Visocinevs for instalada pelo NOVA Repository, o gerenciador do Kodi resolverá os dois scrapers e instalará também as dependências transitivas declaradas por cada scraper, como `xbmc.python`, `xbmc.metadata` e, quando exigido pela versão do scraper, módulos adicionais como `script.module.imdbratings`. Esses componentes são fornecidos pelo Kodi e/ou pelo repositório oficial. Não devem ser copiados manualmente para o ZIP de bootstrap.

O NOVA Repository disponibiliza o manifesto e o pacote da Visocinevs com o ABI gráfico correto para Nexus e Omega/Piers. O instalador inicial continua sendo um único arquivo: `repository.nova-1.0.4.zip`.

## Interface

- Tela inicial com arte, título, ano, gênero, duração e sinopse da biblioteca.
- Prateleiras horizontais de filmes adicionados recentemente e itens em andamento.
- Páginas de filmes e séries com destaque dinâmico e capas verticais.
- Barra superior para perfis, pesquisa, início, séries, filmes, jogos, favoritos, add-ons e configurações.
- Botões de reprodução e informações usando ações nativas do Kodi.
- Navegação projetada para controle remoto e teclado.

Para exibir pôsteres, fanart, ano, gêneros e sinopses, os itens precisam estar adicionados à biblioteca Kodi e possuir esses metadados e artes. Os scrapers são usados para importar esses metadados para a biblioteca; a skin os apresenta na interface.

## Instalação pelo repositório Kodi

1. Habilite o repositório oficial **Kodi Add-on Repository** e mantenha-o habilitado.
2. Instale ou atualize o **NOVA Repository** usando `repository.nova-1.0.4.zip`.
3. Abra **Add-ons → Instalar do repositório → NOVA Repository → Aparência → Skin**.
4. Selecione **Visocinevs 1.0.6 → Instalar**.
5. O Kodi instalará os dois scrapers TMDb e as respectivas dependências automaticamente, desde que o repositório oficial esteja habilitado.

## Limites do conteúdo

A skin e os scrapers não fornecem filmes, séries ou serviços de streaming. Os scrapers apenas consultam metadados e artes para os arquivos que o usuário adiciona à biblioteca Kodi.
