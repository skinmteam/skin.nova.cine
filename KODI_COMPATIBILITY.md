# Kodi compatibility — Visocinevs Repository

The repository is organized by Kodi major version so Kodi installs only the feed intended for its add-on API.

| Kodi | Codename | Skin API (xbmc.gui) | Repository feed |
|---|---|---|---|
| 20 | Nexus | 5.16.0 | `nexus/` |
| 21 | Omega | 5.17.0 | `omega/` |
| 22 | Piers | 5.17.0 | `omega/` (API-compatible 5.17.0) |

The Visocinevs skin declares `xbmc.gui 5.17.0`; therefore it is offered to Kodi 21+ only, not Nexus 20. The repository installer is:

`https://raw.githubusercontent.com/skinmteam/skin.nova.cine/main/omega/repository.nova/repository.nova-1.0.4.zip`

For the Kodi Android app: Settings → Add-ons → Install from zip file → choose the downloaded repository ZIP → Install from repository → NOVA Repository → Visocinevs.

Compatibility is determined by the actual skin API and dependencies, not by changing version labels alone. TMDb movie and TV information providers are declared as dependencies and Kodi resolves their dependencies through the official repository.
