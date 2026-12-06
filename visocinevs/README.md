# Visocinevs — Skin para Kodi 1.0.4

Skin independente com interface cinematográfica em azul, preto e branco e o símbolo VS fornecido para o projeto. O layout usa barra de navegação superior, destaque dinâmico e prateleiras horizontais de conteúdo.

## Compatibilidade e dependências
- Identificador: `skin.visocinevs`
- Versão: `1.0.4`
- Resolução padrão: 1920×1080 (16:9)
- Dependência obrigatória: `xbmc.gui >= 5.17.0`
- Alvo: Kodi 21 Omega e Kodi 22 Piers
- Kodi 20 Nexus e versões anteriores não são suportados por esta versão.
- Não há dependências externas de terceiros: a interface usa janelas, controles e ações nativas do Kodi.

A dependência `xbmc.gui` é declarada em `addon.xml`. O gerenciador de complementos do Kodi resolve dependências a partir desse manifesto. Não foram adicionados módulos ou scripts não utilizados.

## Interface
- Tela inicial com arte, título, ano, gênero, duração e sinopse da biblioteca.
- Prateleiras horizontais de filmes adicionados recentemente e itens em andamento.
- Páginas de filmes e séries com destaque dinâmico e capas verticais.
- Barra superior para perfis, pesquisa, início, séries, filmes, jogos, favoritos, add-ons e configurações.
- Botões de reprodução e informações usando ações nativas do Kodi.
- Navegação projetada para controle remoto e teclado.

Para exibir pôsteres, fanart, ano, gêneros e sinopses, os itens precisam estar adicionados à biblioteca Kodi e possuir esses metadados e artes.

## Instalação pelo repositório Kodi
Depois de instalar o complemento **NOVA Repository**:
1. Abra **Add-ons → Instalar do repositório**.
2. Abra **NOVA Repository**.
3. Entre em **Aparência → Skin**.
4. Selecione **Visocinevs → Instalar**.

Para adicionar o NOVA Repository pela primeira vez, habilite **Fontes desconhecidas** em Configurações → Sistema → Add-ons e instale `repository.nova-1.0.3.zip` da pasta `repository.nova/` deste projeto.

## Limites do conteúdo
A skin é apenas a interface do Kodi. Ela não fornece filmes, séries, jogos, contas ou serviços de streaming. As fileiras dependem dos itens existentes na biblioteca e os jogos dependem dos complementos e configurações de jogos instalados no Kodi.