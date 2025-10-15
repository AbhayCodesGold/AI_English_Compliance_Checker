import pytest
from src.grammar.rule_engine import GrammarRuleEngine

@pytest.fixture
def engine():
    return GrammarRuleEngine()

def test_detect_basic_issues(engine):
    text = "this is wrong sentence it need fix"
    issues = engine.check_rules(text)
    assert isinstance(issues, list)
    assert any("grammar" in i["type"].lower() for i in issues)

def test_empty_text(engine):
    issues = engine.check_rules("")
    assert issues == []
