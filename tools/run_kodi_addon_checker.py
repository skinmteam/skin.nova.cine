#!/usr/bin/env python3
"""Run Kodi's official add-on checker without downloading remote repo catalogs."""
import kodi_addon_checker.check_addon as checker
from kodi_addon_checker import ValidKodiVersions
from kodi_addon_checker.__main__ import main


class EmptyRepository:
    """Empty catalogue used because dependency checks are explicitly skipped."""

    def __contains__(self, addon_id):
        return False

    def find(self, addon_id):
        return None

    def rdepends(self, addon_id):
        return []


# The official checker otherwise downloads every official branch catalogue
# before running local schema, XML, metadata, artwork and file checks.
checker.get_all_repo_addons = lambda: {
    branch: EmptyRepository() for branch in ValidKodiVersions
}

if __name__ == "__main__":
    main()
