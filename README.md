# NOVA e Visocinevs — skins para Kodi

Este repositório público distribui duas skins independentes para Kodi: NOVA e Visocinevs. O **NOVA Repository 1.0.4** seleciona automaticamente o catálogo compatível com a versão do Kodi instalada.

## Dependências da Visocinevs 1.0.6

A Visocinevs declara três dependências obrigatórias no `addon.xml`:
- `xbmc.gui`: API gráfica do Kodi, com ABI compatível com Nexus, Omega e Piers.
- `metadata.themoviedb.org.python >= 3.3.0`: scraper oficial TMDb de filmes.
- `metadata.tvshows.themoviedb.org.python >= 1.7.14`: scraper oficial TMDb de séries.

Os dois scrapers são mantidos pela Team Kodi e publicados no repositório oficial de complementos do Kodi. O repositório oficial precisa estar habilitado. Ao instalar a Visocinevs, o gerenciador de complementos do Kodi resolve automaticamente os dois scrapers e suas dependências transitivas, como `xbmc.python`, `xbmc.metadata` e quaisquer módulos adicionais exigidos pela versão instalada.

Não copie os scrapers oficiais nem bibliotecas do Kodi para dentro de um segundo ZIP. O instalador único da página é `repository.nova-1.0.4.zip`; ele instala o catálogo NOVA. A skin e os scrapers são baixados pelo gerenciador de complementos a partir dos repositórios correspondentes.

## Instalação

1. Mantenha habilitado o **Kodi Add-on Repository** oficial.
2. Instale ou atualize `repository.nova-1.0.4.zip`.
3. Abra **Add-ons → Instalar do repositório → NOVA Repository → Aparência → Skin**.
4. Selecione **Visocinevs 1.0.6 → Instalar**.
5. O Kodi instala também os dois scrapers TMDb e suas dependências transitivas.

A página principal oferece apenas o ZIP do repositório, não o ZIP da skin separado.

## Compatibilidade

- Kodi Nexus 20: `xbmc.gui 5.16.0`.
- Kodi Omega 21 e Piers 22: `xbmc.gui 5.17.0`.

## Conteúdo

A skin usa a biblioteca do Kodi. Os scrapers importam metadados e artes dos arquivos que o usuário adiciona à biblioteca; eles não fornecem filmes, séries nem serviços de streaming.

Projeto independente, sem vínculo oficial com a Kodi Foundation.


## Identidade Visocinevs

![Símbolo Visocinevs — V/S azul, branco e preto](visocinevs/logo.svg)

A arte vetorial do símbolo está em [`visocinevs/logo.svg`](visocinevs/logo.svg) e também na pasta do pacote Omega. Consulte [`KODI_COMPATIBILITY.md`](KODI_COMPATIBILITY.md) para a matriz de versões e o endereço do ZIP instalador.
