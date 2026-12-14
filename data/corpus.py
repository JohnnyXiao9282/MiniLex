"""Phase 1: corpus loading and train/validation splitting."""


class Corpus:
  """Holds raw text and produces a contiguous train/validation split."""

  def __init__(self, text: str):
    """Store the text.

    Raises ValueError if text is empty.
    """
    # TODO: validate and store text
    raise NotImplementedError

  @classmethod
  def from_file(cls, path: str, encoding: str = "utf-8") -> "Corpus":
    """Read a file, normalize "\\r\\n" to "\\n", and return a Corpus."""
    # TODO: read file, normalize line endings, return cls(text)
    raise NotImplementedError

  def __len__(self) -> int:
    """Return the number of characters in the corpus."""
    # TODO
    raise NotImplementedError

  def split(self, val_fraction: float = 0.1) -> tuple:
    """Return (train_text, val_text) using a contiguous split.

    Split index is int(len(text) * (1 - val_fraction)).
    Raises ValueError unless 0 < val_fraction < 1.
    """
    # TODO: validate val_fraction, slice text at the split index
    raise NotImplementedError
