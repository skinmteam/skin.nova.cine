# Visocinevs — Skin para Kodi 1.0.3

Skin independente com interface cinematográfica em azul, preto e branco e monograma VS. O layout usa uma barra de navegação superior, destaques com metadados da biblioteca e prateleiras horizontais de conteúdo.

## Compatibilidade
- Identificador: `skin.visocinevs`
- Versão: `1.0.3`
- Resolução padrão: 1920×1080 (16:9)
- Dependência declarada: `xbmc.gui 5.17.0`
- Alvo: Kodi 21 Omega e Kodi 22 Piers
- Kodi 20 Nexus e versões anteriores não são suportados por esta versão.

## Interface
- Tela inicial com arte, título, ano, gênero, duração e sinopse extraídos do item em destaque da biblioteca.
- Prateleiras horizontais de filmes adicionados recentemente e itens em andamento.
- Páginas de filmes e séries com destaque dinâmico e capas verticais.
- Barra superior para perfis, pesquisa da biblioteca, início, séries, filmes, jogos, favoritos, add-ons e configurações.
- Pesquisa conectada ao comando nativo `VideoLibrary.Search`.
- Botões de reprodução e informações usando ações nativas do Kodi.
- Navegação projetada para controle remoto e teclado.

A seleção de conteúdo é fornecida pela biblioteca Kodi. O destaque muda conforme o item selecionado na prateleira. Para mostrar pôsteres, fanart, ano, gêneros e sinopses, os arquivos precisam estar adicionados à biblioteca e ter metadados e artes disponíveis.

## Instalação pelo repositório Kodi
A Visocinevs está publicada no catálogo **NOVA Repository**. Depois de instalar o complemento do repositório uma única vez:

1. Abra **Add-ons**.
2. Selecione **Instalar do repositório**.
3. Abra **NOVA Repository**.
4. Entre em **Aparência → Skin**.
5. Selecione **Visocinevs** e escolha **Instalar**.

### Instalar o NOVA Repository pela primeira vez
Caso o repositório ainda não esteja instalado, habilite **Fontes desconhecidas** em Configurações → Sistema → Add-ons e instale `repository.nova-1.0.3.zip`, disponível na pasta `repository.nova/` deste projeto. Depois disso, instale e atualize a skin pela opção **Instalar do repositório**.

## Limites do conteúdo
A skin é apenas a interface do Kodi. Ela não fornece filmes, séries, jogos, contas ou serviços de streaming. As fileiras dependem dos itens existentes na biblioteca e os jogos dependem dos complementos e configurações de jogos instalados no Kodi.