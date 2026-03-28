"""Parse voting results from Riksdagen protocol texts.

Supports three eras:
  - 1971–1992: OCR-scanned prose protocols
  - 1993/94–2001/02: Word-processed snabbprotokoll
  - 2002/03+:  Structured HTML votering documents
"""

import re
from dataclasses import dataclass, field


@dataclass
class VoteringResult:
    ja: int | None = None
    nej: int | None = None
    avstar: int | None = None
    franvarande: int | None = None
    partier: dict[str, str] = field(default_factory=dict)
    metod: str = "okänd"   # "acklamation" | "omröstning" | "okänd"
    källa: str = ""


class ProtParser:
    """Extract voting results from Riksdagen protocol texts."""

    @staticmethod
    def rm_to_year(rm: str) -> int:
        """Convert riksmöte string to start year.

        Returns 0 for invalid/unrecognized input (sentinel for "unknown era").

        Examples:
            "1971"    -> 1971
            "1975/76" -> 1975
            "2002/03" -> 2002
            "okänd"   -> 0
        """
        match = re.match(r"^(\d{4})(?:/\d{2,4})?$", rm.strip())
        if not match:
            return 0
        return int(match.group(1))
