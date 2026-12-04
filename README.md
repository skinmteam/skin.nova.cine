# NOVA Skin para Kodi · 0.3.0

**NOVA** é uma skin original de Kodi, projetada para TV e controle remoto: uma home de destaque, hubs de filmes e séries, navegação por biblioteca e cards de arte cinematográfica.

## Direção visual e pesquisa
A interface combina padrões de descoberta observados em serviços de streaming, sem reproduzir suas marcas, capturas de tela ou artwork:
- **Netflix TV (redesign divulgado em maio de 2025):** atalhos claros no topo, informações do título em foco e recomendações adaptáveis. [Fonte oficial](https://about.netflix.com/pt_br/news/unveiling-our-innovative-new-tv-experience)
- **Prime Video:** organização em hubs e categorias de entretenimento, com sinalização de acesso a conteúdos. [Prime Video](https://www.primevideo.com/)
- **Disney+:** descoberta por franquias/marcas e fileiras temáticas. [Disney+](https://www.disneyplus.com/)
- **Arctic Fuse 3:** referência de skin Kodi para estudar layouts, widgets e estrutura de janelas. [Repositório](https://github.com/jurialmunkey/skin.arctic.fuse.3). É licenciado CC BY-NC-SA 4.0; NOVA não incorpora seus arquivos ou imagens.

## O que já está no protótipo
- Home com hero de biblioteca e botões de acesso.
- Menu Início / Filmes / Séries / Minha Lista / Buscar / Ajustes.
- Fileiras Continue Assistindo, Filmes Recentes e Episódios Recentes.
- Cards focáveis e arte abstrata original gerada durante o build.
- Tela de navegação de vídeos com pôster e metadados.
- ZIP instalável gerado automaticamente pelo GitHub Actions.

## Instalação
1. Baixe [dist/skin.nova.zip](https://github.com/skinmteam/skin.nova.cine/raw/main/dist/skin.nova.zip).
2. Kodi → **Add-ons → Instalar de um arquivo ZIP**.
3. Kodi → **Configurações → Interface → Skin → NOVA**.

## Desenvolvimento
O projeto está em fase de protótipo. Ainda é necessário validar XMLs em versões suportadas do Kodi, testar navegação/foco com diferentes controles, completar as opções de personalização e revisar acessibilidade/desempenho. O pacote não fornece filmes, séries ou serviços de streaming.

O workflow **Build NOVA Kodi ZIP** gera assets e atualiza o pacote em `dist/skin.nova.zip`.

## Licença
Código e artes geradas para NOVA: MIT, salvo indicação específica em arquivos individuais.