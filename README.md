# NOVA Skin para Kodi · 0.3.0

NOVA é uma skin independente para Kodi, com interface de televisão e navegação por controle remoto.

## Tudo hospedado em um só lugar

Os arquivos de instalação, o catálogo e os pacotes ficam no próprio repositório público do GitHub. Não é necessário ativar GitHub Pages nem contratar outra hospedagem.

## Instalar ou corrigir o NOVA Repository

**ZIP de instalação direta (versão 1.0.1):**

[Baixar repository.nova-1.0.1.zip](https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/repository.nova/repository.nova-1.0.1.zip)

**Use este endereço completo para baixar o ZIP.** Não use o endereço da pasta `repository.nova/` como se fosse um site de downloads: o GitHub não exibe automaticamente os arquivos ZIP ao abrir uma pasta pela URL `raw.githubusercontent.com`. O link acima aponta para o arquivo .zip exato.

1. Baixe o ZIP acima no aparelho que será usado para instalar o Kodi, ou transfira-o para a TV por USB/rede.
2. No Kodi, habilite Configurações → Sistema → Add-ons → Fontes desconhecidas.
3. Abra Add-ons → Instalar de um arquivo ZIP e selecione `repository.nova-1.0.1.zip`.
4. Depois, entre em Add-ons → Instalar do repositório → NOVA Repository e instale a skin NOVA na categoria Aparência.

**Importante para quem instalou a versão 1.0.0:** ela apontava para um endereço do GitHub Pages que não estava ativo. Instale o ZIP 1.0.1 acima para substituir o endereço antigo.

## Endereços usados pelo Kodi

O repositório lê o catálogo e os pacotes diretamente do GitHub:

- `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/addons.xml`
- `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/addons.xml.md5`
- `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/`

A pasta `omega/` contém o catálogo, o repositório e o ZIP versionado da skin. O workflow gera e valida os arquivos e publica as alterações no mesmo repositório GitHub.

## Compatibilidade e testes

A skin declara dependência `xbmc.gui 5.17.0`. O workflow valida XML, estrutura dos ZIPs, catálogo e checksums; isso não substitui um teste de instalação e navegação em uma TV com Kodi.

## Licença

Código e artes geradas para NOVA: MIT, salvo indicação específica em arquivos individuais.
