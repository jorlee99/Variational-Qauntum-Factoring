import pytest
from sympy import Symbol

from vqf.preprocessing_rules import rule_1, rule_2, rule_3, rule_4, rule_5


@pytest.mark.parametrize(
    "clause, exp_known_terms",
    [
        (Symbol("p_1") * Symbol("q_1") - 1, {Symbol("p_1"): 1, Symbol("q_1"): 1}),
        (Symbol("p_1") * Symbol("q_1") + 1, {}),
        (Symbol("p_1") + Symbol("q_1") - 1, {}),
        (Symbol("p_1") * Symbol("q_1") + Symbol("q_2"), {}),
        (1 - Symbol("p_1"), {}),
    ],
)
def test_rule_1(clause, exp_known_terms):
    known_terms = rule_1(clause)
    assert known_terms == exp_known_terms


@pytest.mark.parametrize(
    "clause, exp_known_terms",
    [
        (
            Symbol("p_1") + Symbol("q_1") - 1,
            {Symbol("q_1"): 1 - Symbol("p_1"), Symbol("p_1") * Symbol("q_1"): 0},
        ),
        (Symbol("p_1") * Symbol("q_1") - 1, {}),
        (Symbol("p_1") * Symbol("q_1") + 1, {}),
        (Symbol("p_1") * Symbol("q_1") + Symbol("q_2"), {}),
        (1 - Symbol("p_1"), {}),
    ],
)
def test_rule_2(clause, exp_known_terms):
    known_terms = rule_2(clause)
    assert known_terms == exp_known_terms


@pytest.mark.parametrize(
    "clause, exp_known_terms",
    [
        (1 - Symbol("p_1"), {Symbol("p_1"): 1}),
        (Symbol("p_1") - 1, {Symbol("p_1"): 1}),
        (-2 + 2 * Symbol("q_5"), {Symbol("q_5"): 1}),
        (5 + 5 * Symbol("p_1"), {}),
        (-4 - 4 * Symbol("p_1"), {}),
        (Symbol("p_1") + Symbol("q_1") - 1, {}),
        (Symbol("p_1") * Symbol("q_1") - 1, {}),
        (Symbol("p_1") * Symbol("q_1") + 1, {}),
        (Symbol("p_1") * Symbol("q_1") + Symbol("q_2"), {}),
    ],
)
def test_rule_3(clause, exp_known_terms):
    known_terms = rule_3(clause)
    assert known_terms == exp_known_terms


@pytest.mark.parametrize(
    "clause, exp_known_terms",
    [
        (
            Symbol("p_1") * Symbol("q_1") + Symbol("q_2"),
            {Symbol("p_1") * Symbol("q_1"): 0, Symbol("q_2"): 0},
        ),
        (Symbol("p_1"), {Symbol("p_1"): 0}),
        (Symbol("p_1") * Symbol("p_2"), {Symbol("p_1") * Symbol("p_2"): 0}),
        (Symbol("q_1") + Symbol("q_2"), {Symbol("q_1"): 0, Symbol("q_2"): 0}),
        (Symbol("p_1") * -Symbol("q_1") + Symbol("q_2"), {}),
        (Symbol("p_1") * -Symbol("q_1") - Symbol("q_2"), {}),
        (Symbol("q_1") - Symbol("q_2"), {}),
        (-Symbol("q_1") + Symbol("q_2"), {}),
        (Symbol("p_1") + Symbol("q_1") - 1, {}),
        (Symbol("p_1") * Symbol("q_1") - 1, {}),
        (Symbol("p_1") * Symbol("q_1") + 1, {}),
        (1 - Symbol("p_1"), {}),
    ],
)
def test_rule_4(clause, exp_known_terms):
    known_terms = rule_4(clause)
    assert known_terms == exp_known_terms


@pytest.mark.parametrize(
    "clause, exp_known_terms",
    [
        (
            Symbol("p_1") + Symbol("q_2") - 2,
            {Symbol("p_1"): 1, Symbol("q_2"): 1},
        ),
        (
            Symbol("q_1") + Symbol("q_2") + Symbol("q_3") - 3,
            {Symbol("q_1"): 1, Symbol("q_2"): 1, Symbol("q_3"): 1},
        ),
        (Symbol("p_1") * Symbol("q_1") - 1, {Symbol("p_1") * Symbol("q_1"): 1}),
        (
            Symbol("p_1") * -Symbol("q_1") - Symbol("q_2") + 2,
            {},
        ),
        (
            Symbol("p_1") * Symbol("q_1") + Symbol("q_2"),
            {},
        ),
        (
            Symbol("q_1") + Symbol("q_2"),
            {},
        ),
        (
            Symbol("p_1") * -Symbol("q_1") + Symbol("q_2"),
            {},
        ),
        (
            Symbol("p_1") * -Symbol("q_1") - Symbol("q_2"),
            {},
        ),
        (Symbol("q_1") - Symbol("q_2"), {}),
        (-Symbol("q_1") + Symbol("q_2"), {}),
        (Symbol("p_1") + Symbol("q_1") - 1, {}),
        (Symbol("p_1") * Symbol("q_1") + 1, {}),
        (1 - Symbol("p_1"), {}),
    ],
)
def test_rule_5(clause, exp_known_terms):
    known_terms = rule_5(clause)
    assert known_terms == exp_known_terms
