class Corpus:
  def __init__(self, text: str):
    if not text:
      raise ValueError("text must not be empty")
    self.text = text

  @classmethod
  def from_file(cls, path: str, encoding: str = "utf-8") -> "Corpus":
    with open(path, "r", encoding=encoding, newline="") as f:
      text = f.read()
    text = text.replace("\r\n", "\n")
    return cls(text)

  def __len__(self) -> int:
    return len(self.text)

  def split(self, val_fraction: float = 0.1) -> tuple:
    if not 0 < val_fraction < 1:
      raise ValueError("val_fraction must be in (0, 1)")
    idx = int(len(self.text) * (1 - val_fraction))
    return self.text[:idx], self.text[idx:]