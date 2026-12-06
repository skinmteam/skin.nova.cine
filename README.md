# NOVA e Visocinevs — skins para Kodi

Este repositório público distribui duas skins independentes para Kodi: NOVA e Visocinevs. O **NOVA Repository 1.0.4** seleciona automaticamente o catálogo e os pacotes compatíveis com a versão do Kodi instalada.

## Dependências da Visocinevs

A Visocinevs não depende de scripts ou complementos externos de terceiros. Sua única dependência declarada é `xbmc.gui`, a API gráfica que faz parte da própria instalação do Kodi.

O NOVA Repository publica o manifesto da skin com a ABI correspondente e mantém o pacote no mesmo catálogo:
- **Kodi Nexus 20:** `xbmc.gui 5.16.0`, catálogo `nexus/`.
- **Kodi Omega 21 e Piers 22:** `xbmc.gui 5.17.0`, catálogo `omega/`.

O repositório usa a versão de `xbmc.addon` fornecida pelo Kodi para selecionar o diretório correto. Não se deve copiar um ZIP de `xbmc.gui` para um repositório externo: é um complemento de sistema, distribuído com o Kodi.

Quando uma dependência externa vier a ser necessária, ela deverá ser declarada em `addon.xml`, cadastrada no `addons.xml` do catálogo correspondente e publicada com seu ZIP, manifesto e checksum. A validação automática reprova dependências externas sem pacote no catálogo.

## Instalar ou atualizar a Visocinevs pelo Kodi

Se o **NOVA Repository** já estiver instalado, atualize o complemento **NOVA Repository** para a versão **1.0.4**. Depois:
1. Abra **Add-ons → Instalar do repositório**.
2. Selecione **NOVA Repository**.
3. Abra **Aparência → Skin**.
4. Selecione **Visocinevs → Instalar**.

A versão publicada da skin é **1.0.5**.

### Instalar o NOVA Repository pela primeira vez
1. Habilite **Fontes desconhecidas** em Configurações → Sistema → Add-ons.
2. Baixe `repository.nova-1.0.4.zip` na pasta `repository.nova/` deste projeto.
3. No Kodi, selecione **Add-ons → Instalar de um arquivo ZIP** e abra esse arquivo.
4. Volte a **Instalar do repositório → NOVA Repository → Aparência → Skin → Visocinevs**.

## Identidade visual e conteúdo

O ícone da skin usa o símbolo VS azul e branco enviado para o projeto. O NOVA Repository mantém identidade e ícone próprios. Imagens, títulos e metadados do destaque vêm da biblioteca configurada no Kodi. A skin não fornece catálogo de filmes, séries, jogos nem serviços de streaming.

## Catálogos técnicos

- Nexus 20: `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/nexus/addons.xml`
- Omega 21 / Piers 22: `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/addons.xml`

O projeto é independente e não possui vínculo oficial com a Kodi Foundation.