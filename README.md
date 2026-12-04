# NOVA Skin para Kodi · 0.3.0

NOVA é uma skin original de Kodi orientada para televisão e controle remoto.

## Instalação pelo repositório NOVA

A publicação segue o formato de repositório do Kodi: complemento de repositório para bootstrap, catálogo `addons.xml`, checksum MD5, pacotes em pastas por ID e versão, e índices HTML para o Gerenciador de arquivos.

**URL da fonte no Kodi (depois de publicar o GitHub Pages):**

`https://skinmteam.github.io/skin.nova.cine/repository.nova/`

Nome da fonte: `repository.nova`.

1. No GitHub, abra **Settings → Pages** do repositório `skin.nova.cine`.
2. Em **Build and deployment → Source**, selecione **GitHub Actions** e salve.
3. Aguarde o workflow **Build and publish NOVA Kodi repository** ficar verde.
4. No Kodi, habilite **Configurações → Sistema → Add-ons → Fontes desconhecidas**.
5. Em **Add-ons → Instalar de um arquivo ZIP**, entre na fonte `repository.nova` e instale `repository.nova-1.0.0.zip`.
6. Vá em **Add-ons → Instalar do repositório → NOVA Repository** e instale **NOVA** na categoria de skins.

O ZIP de bootstrap também é publicado em `dist/repository.nova-1.0.0.zip`, para instalação manual quando necessário.

## Estrutura publicada

- `repository.nova/`: índice do diretório e ZIP inicial do repositório.
- `omega/addons.xml` e `omega/addons.xml.md5`: catálogo e checksum.
- `omega/repository.nova/`: metadados e pacote do próprio repositório.
- `omega/skin.nova/`: metadados, arte e pacote versionado da skin.

## Compatibilidade e testes

A skin declara dependência `xbmc.gui 5.17.0`; a compatibilidade final deve ser conferida na versão do Kodi instalada na TV. O workflow valida XML, estrutura dos ZIPs, catálogo e checksums. Isso não substitui teste de instalação e navegação em um dispositivo Kodi real.

## Desenvolvimento

Referências funcionais de navegação: Netflix TV, Prime Video, Disney+ e skins Kodi como Arctic Fuse 3. NOVA mantém identidade, código e arte próprios; não incorpora pacotes nem imagens de terceiros.

## Licença

Código e artes geradas para NOVA: MIT, salvo indicação específica em arquivos individuais.
