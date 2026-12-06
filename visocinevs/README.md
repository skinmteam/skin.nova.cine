# Visocinevs — Skin para Kodi 1.0.5

Skin independente com interface cinematográfica em azul, preto e branco e o símbolo VS fornecido para o projeto. O layout usa barra de navegação superior, destaque dinâmico e prateleiras horizontais de conteúdo.

## Compatibilidade e dependências
- Identificador: `skin.visocinevs`
- Versão: `1.0.5`
- Resolução padrão: 1920×1080 (16:9)
- Kodi Nexus 20: pacote requer `xbmc.gui 5.16.0`
- Kodi Omega 21 e Piers 22: pacote requer `xbmc.gui 5.17.0`
- Não há dependências externas de terceiros. A skin usa janelas, controles e ações nativas do Kodi.

O NOVA Repository seleciona automaticamente o catálogo e o pacote com a dependência correta para a versão do Kodi instalada. A dependência `xbmc.gui` é um complemento de sistema fornecido pelo próprio Kodi; por isso, não existe um ZIP de `xbmc.gui` dentro do NOVA Repository. O manifesto da skin e a entrada publicada no catálogo declaram a versão mínima adequada a cada ramo do Kodi.

## Interface
- Tela inicial com arte, título, ano, gênero, duração e sinopse da biblioteca.
- Prateleiras horizontais de filmes adicionados recentemente e itens em andamento.
- Páginas de filmes e séries com destaque dinâmico e capas verticais.
- Barra superior para perfis, pesquisa, início, séries, filmes, jogos, favoritos, add-ons e configurações.
- Botões de reprodução e informações usando ações nativas do Kodi.
- Navegação projetada para controle remoto e teclado.

Para exibir pôsteres, fanart, ano, gêneros e sinopses, os itens precisam estar adicionados à biblioteca Kodi e possuir esses metadados e artes.

## Instalação pelo repositório Kodi
Depois de instalar ou atualizar o complemento **NOVA Repository**:
1. Abra **Add-ons → Instalar do repositório**.
2. Abra **NOVA Repository**.
3. Entre em **Aparência → Skin**.
4. Selecione **Visocinevs → Instalar**.

Na primeira instalação do repositório, habilite **Fontes desconhecidas** em Configurações → Sistema → Add-ons e instale `repository.nova-1.0.4.zip` da pasta `repository.nova/`. O NOVA Repository escolhe a lista de complementos compatível automaticamente.

## Limites do conteúdo
A skin é apenas a interface do Kodi. Ela não fornece filmes, séries, jogos, contas ou serviços de streaming. As fileiras dependem dos itens existentes na biblioteca e os jogos dependem dos complementos e configurações de jogos instalados no Kodi.