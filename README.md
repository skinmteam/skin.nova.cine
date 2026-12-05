# NOVA Skin para Kodi · 0.3.1

NOVA é uma skin independente para Kodi, com interface de televisão e navegação por controle remoto.

## Compatibilidade

Esta versão usa a API de skin `xbmc.gui 5.17.0`, correspondente ao Kodi 21 Omega e compatível com versões posteriores que preservem essa ABI. **Requer Kodi 21.0 ou superior.** Em versões anteriores, o Kodi não oferece a dependência mínima necessária e não instalará a skin.

## Instalação correta: repositório primeiro, skin depois

O Kodi trabalha com um repositório de add-ons: primeiro você instala o ZIP do repositório; depois, dentro do Kodi, abre esse repositório e instala a skin a partir do catálogo. Não instale o ZIP do repositório como se fosse a skin.

**1. ZIP do repositório NOVA (versão 1.0.2):**

[Baixar repository.nova-1.0.2.zip](https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/repository.nova/repository.nova-1.0.2.zip)

**2. No Kodi:**
1. Abra Configurações → Sistema → Add-ons e habilite Fontes desconhecidas.
2. Entre em Add-ons → Instalar de um arquivo ZIP.
3. Selecione `repository.nova-1.0.2.zip`.
4. Aguarde o Kodi confirmar a instalação do NOVA Repository.
5. Entre em Add-ons → Instalar do repositório → NOVA Repository → Aparência → Skin.
6. Selecione NOVA e pressione Instalar. O Kodi deverá resolver as dependências e baixar o pacote da skin pelo repositório.
7. Depois da instalação, confirme a troca para a skin NOVA.

## Endereços usados pelo Kodi

O repositório lê o catálogo e os pacotes diretamente do GitHub:

- `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/addons.xml`
- `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/addons.xml.md5`
- `https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/`

O catálogo anuncia o pacote versionado em `omega/skin.nova/skin.nova-0.3.1.zip`. O Kodi resolve esse caminho usando o `datadir` configurado no manifesto do repositório.

## Verificações automáticas

O build executa o verificador oficial de add-ons do Kodi e testes adicionais para manifestos XML, versão mínima do Kodi, resolução da skin, estrutura dos ZIPs, catálogo, endereços e checksums. A aprovação automatizada verifica os arquivos e pacotes; ela não substitui o teste final no dispositivo Android/TV com a versão do Kodi instalada.

## Licença

Código e artes geradas para NOVA: MIT, salvo indicação específica em arquivos individuais.
