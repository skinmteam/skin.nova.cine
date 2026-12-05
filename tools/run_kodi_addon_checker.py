#!/usr/bin/env python3
"""Run Kodi's official add-on checker without downloading remote repo catalogs.

The upstream checker always downloads every official Kodi branch catalogue,
even when dependency checks are disabled. NOVA's local CI checks only need
the checker’s schema, XML, metadata, artwork, file and compatibility rules.
Dependency availability is checked separately by the user's installed Kodi
when installing from the configured repository.
"""
import kodi_addon_checker.check_addon as checker
from kodi_addon_checker.__main__ import main


class EmptyRepository:
    """Empty catalogue used because --skip-dependency-checks is explicit."""

    def __contains__(self, addon_id):
        return False

    def find(self, addon_id):
        return None

    def rdepends(self, addon_id):
        return []


# Keep the official checker on the target ABI branch, but avoid its network
# catalogue downloads. All local checks in check_addon.start still execute.
checker.get_all_repo_addons = lambda: {"omega": EmptyRepository()}

if __name__ == "__main__":
    main()
