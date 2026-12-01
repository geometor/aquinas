import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from photon_platform.publish.global_conf import *  # noqa: E402, F403

import geometor.aquinas as module  # noqa: E402

version = module.__version__

org = "geometor"
org_name = "GEOMETOR"

repo = "aquinas"
repo_name = "aquinas"

setup_globals(org, org_name, repo, repo_name)  # noqa: F405

site_title = "St. Thomas Aquinas"
project = site_title
html_title = f"{site_title} • {org_name}"
author = "Sanctus Thomas de Aquino, O.P."
copyright = "Public Domain Latin Editions • Digital Codex & Translations GEOMETOR"

_REPO_ROOT = Path(__file__).resolve().parents[1]
_WORKSPACE_ROOT = _REPO_ROOT.parent

# Register local sister inventories (offline-first); prune unreachable remote-only entries
for _sister in ("euclid", "elements", "aristotle", "plato", "proclus", "hoenen", "pacioli", "pappus"):
    _inv = (_WORKSPACE_ROOT / _sister / "docs" / "objects.inv").resolve()
    if _inv.is_file():
        intersphinx_mapping[_sister] = (  # noqa: F405
            f"https://geometor.github.io/{_sister}",
            (str(_inv), None),
        )

intersphinx_mapping = {  # noqa: F405
    _k: _v
    for _k, _v in intersphinx_mapping.items()  # noqa: F405
    if isinstance(_v, tuple) and len(_v) == 2 and _v[1] is not None
}
