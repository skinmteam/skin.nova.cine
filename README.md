# NOVA Skin para Kodi · 0.3.0

NOVA é uma skin original para Kodi, com interface de televisão e navegação por controle remoto.

## Instalar pelo repositório NOVA

**URL da pasta inicial (a pasta deve exibir repository.nova-1.0.0.zip):**

https://skinmteam.github.io/skin.nova.cine/repository.nova/

O pacote inicial também fica versionado dentro da pasta repository.nova/ no GitHub. O repositório online do Kodi usa a estrutura omega/addons.xml, omega/addons.xml.md5 e omega/<id>/<id>-<versão>.zip.

1. No GitHub, abra Settings → Pages do repositório skin.nova.cine.
2. Em Build and deployment → Source, selecione GitHub Actions e salve. Sem habilitar o Pages, o workflow gera e valida os ZIPs, mas o endereço skinmteam.github.io não publica a pasta para a TV.
3. Confirme que o workflow Build and publish NOVA Kodi repository terminou com sucesso, inclusive a etapa Deploy NOVA Kodi repository to GitHub Pages.
4. No Kodi, habilite Configurações → Sistema → Add-ons → Fontes desconhecidas.
5. Em Add-ons → Instalar de um arquivo ZIP, adicione como fonte a URL acima, abra repository.nova e selecione repository.nova-1.0.0.zip.
6. Depois, entre em Add-ons → Instalar do repositório → NOVA Repository e instale NOVA na categoria de skins.

## O que precisa aparecer na TV

Ao abrir a pasta repository.nova/, o navegador do Kodi deve listar:
- repository.nova-1.0.0.zip
- repository.nova-1.0.0.zip.md5

Depois de instalar esse ZIP inicial, o repositório busca o catálogo e os pacotes na pasta omega/:
- omega/addons.xml
- omega/addons.xml.md5
- omega/repository.nova/repository.nova-1.0.0.zip
- omega/skin.nova/skin.nova-0.3.0.zip

## Download direto de emergência

https://github.com/skinmteam/skin.nova.cine/raw/refs/heads/main/repository.nova/repository.nova-1.0.0.zip

Use o download direto somente se o navegador do Kodi não listar a pasta. Para a instalação pelo catálogo e as atualizações automáticas, o GitHub Pages precisa estar ativo.

## Compatibilidade e testes

A skin declara dependência xbmc.gui 5.17.0. A compatibilidade final deve ser testada na versão do Kodi instalada na TV. O workflow valida XML, estrutura dos ZIPs, catálogo e checksums; isso não substitui um teste de instalação e navegação em um dispositivo Kodi real.

## Licença

Código e artes geradas para NOVA: MIT, salvo indicação específica em arquivos individuais.
