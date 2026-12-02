"""Which edition this server runs (see docs/design/0001-edition-boundary.md).

The server does not load extensions yet, so it always runs the community edition with no
extra features. When the extension mechanism lands, the edition and features will come from
the loaded extensions, never from a list of paid features kept in this repository.
"""

from __future__ import annotations

from app.schemas.edition import EditionRead

COMMUNITY_EDITION = "community"


def current_edition() -> EditionRead:
    return EditionRead(edition=COMMUNITY_EDITION, features=[])
