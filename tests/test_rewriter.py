import pytest
from src.grammar.rewriter import GrammarRewriter
from src.utils.rewriter_utils import clean_text

@pytest.fixture
def rewriter():
    return GrammarRewriter()

def test_rewriter_output_type(rewriter):
    result = rewriter.rewrite_text("this is a example")
    assert isinstance(result, str)
    assert len(result) > 0

def test_clean_text():
    dirty = "this is   a   test. it   works??yes!"
    cleaned = clean_text(dirty)
    assert "  " not in cleaned
    assert cleaned[0].isupper()
