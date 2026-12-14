import pytest
from data.corpus import Corpus


def test_len():
  assert len(Corpus("hello")) == 5


def test_split_reconstructs_text():
  text = "abcdefghij"
  train, val = Corpus(text).split(0.2)
  assert train + val == text


def test_split_sizes():
  train, val = Corpus("abcdefghij").split(0.2)
  assert len(train) == 8
  assert len(val) == 2


@pytest.mark.parametrize("frac", [0, 1, -0.1])
def test_split_invalid_fraction(frac):
  with pytest.raises(ValueError):
    Corpus("hello").split(frac)


def test_from_file_normalizes_newlines(tmp_path):
  p = tmp_path / "a.txt"
  p.write_bytes(b"a\r\nb\r\n")
  assert Corpus.from_file(str(p)).text == "a\nb\n"


def test_empty_raises():
  with pytest.raises(ValueError):
    Corpus("")


def test_split_tiny_text_gives_empty_train():
  # Documents current behavior: no guard against an empty half.
  train, val = Corpus("a").split(0.5)
  assert train == ""
  assert val == "a"
