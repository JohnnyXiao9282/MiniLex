class Vocabulary:
  """Bidirectional token <-> id mapping."""

  def __init__(self, tokens: list, special_tokens: list = None):
    """Special tokens get the lowest ids. ValueError on duplicates."""
    # TODO
    raise NotImplementedError

  @classmethod
  def from_text(cls, text: str, special_tokens: list = None) -> "Vocabulary":
    """Character-level: tokens = sorted(set(text))."""
    # TODO
    raise NotImplementedError

  def __len__(self) -> int:
    # TODO
    raise NotImplementedError

  def __contains__(self, token: str) -> bool:
    # TODO
    raise NotImplementedError

  def token_to_id(self, token: str) -> int:
    """KeyError if unknown."""
    # TODO
    raise NotImplementedError

  def id_to_token(self, idx: int) -> str:
    """IndexError if idx is out of range (including negative)."""
    # TODO
    raise NotImplementedError

  def tokens(self) -> list:
    """All tokens in id order."""
    # TODO
    raise NotImplementedError
