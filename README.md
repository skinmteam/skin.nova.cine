# NOVA Skin para Kodi · 0.3.2

NOVA é uma skin independente para Kodi, com interface de televisão e navegação por controle remoto.

## Compatibilidade

Esta versão usa `xbmc.gui 5.16.0`, a versão recomendada para Kodi 20 Nexus e compatível com versões posteriores. **Requer Kodi 20.0 ou superior.** O verificador oficial de add-ons é executado na linha Nexus para validar a compatibilidade do manifesto e dos arquivos.

## Instalação correta: repositório primeiro, skin depois

O Kodi trabalha com um repositório de add-ons: primeiro você instala o ZIP do repositório; depois, dentro do Kodi, abre esse repositório e instala a skin a partir do catálogo. Não instale o ZIP do repositório como se fosse a skin.

**1. ZIP do repositório NOVA (versão 1.0.3):**

[Baixar repository.nova-1.0.3.zip](https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/repository.nova/repository.nova-1.0.3.zip)

**2. No Kodi:**
1. Abra Configurações → Sistema → Add-ons e habilite Fontes desconhecidas.
2. Entre em Add-ons → Instalar de um arquivo ZIP.
3. Selecione `repository.nova-1.0.3.zip`.
4. Aguarde o Kodi confirmar a instalação do NOVA Repository.
5. Entre em Add-ons → Instalar do repositório → NOVA Repository → Aparência → Skin.
6. Selecione NOVA e pressione Instalar. O Kodi deverá resolver as dependências e baixar o pacote da skin pelo repositório.
7. Depois da instalação, confirme a troca para a skin NOVA.

## Endereços usados pelo Kodi

O repositório lê o catálogo e os pacotes diretamente do GitHub:

- `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/addons.xml`
- `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/addons.xml.md5`
- `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/`

A pasta `omega/` contém o catálogo, o repositório e o ZIP versionado da skin no formato esperado pelo Kodi: `addon-id/addon-id-version.zip`. O ZIP da skin é instalado pelo catálogo do repositório, não pelo ZIP bootstrap.

## Validações

O pipeline executa o verificador oficial `kodi-addon-checker` na linha Nexus e valida adicionalmente os manifestos XML, resolução da skin, dependência do Kodi, estrutura dos ZIPs, catálogo, URLs e checksums. A validação automática verifica os arquivos e pacotes; ela não substitui o teste final de instalação e navegação no aplicativo Kodi do dispositivo.

## Licença

Código e artes geradas para NOVA: MIT, salvo indicação específica em arquivos individuais.
