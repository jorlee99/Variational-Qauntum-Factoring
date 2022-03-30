import pytest
from sympy import Symbol, symbols
from vqf.preprocessing import Preprocessing


@pytest.mark.parametrize(
    "m, exp_m, exp_p, exp_q, exp_z",
    [
        (
            143,
            {0: 1, 1: 1, 2: 1, 3: 1, 4: 0, 5: 0, 6: 0, 7: 1},
            {
                0: 1,
                1: Symbol("p_1"),
                2: Symbol("p_2"),
                3: Symbol("p_3"),
                4: Symbol("p_4"),
                5: Symbol("p_5"),
                6: Symbol("p_6"),
                7: Symbol("p_7"),
            },
            {0: 1, 1: Symbol("q_1"), 2: Symbol("q_2"), 3: Symbol("q_3")},
            {
                (1, 2): Symbol("z_1_2"),
                (1, 3): Symbol("z_1_3"),
                (2, 3): Symbol("z_2_3"),
                (1, 4): Symbol("z_1_4"),
                (2, 4): Symbol("z_2_4"),
                (3, 4): Symbol("z_3_4"),
                (1, 5): Symbol("z_1_5"),
                (2, 5): Symbol("z_2_5"),
                (3, 5): Symbol("z_3_5"),
                (4, 5): Symbol("z_4_5"),
                (1, 6): Symbol("z_1_6"),
                (2, 6): Symbol("z_2_6"),
                (3, 6): Symbol("z_3_6"),
                (4, 6): Symbol("z_4_6"),
                (5, 6): Symbol("z_5_6"),
                (1, 7): Symbol("z_1_7"),
                (2, 7): Symbol("z_2_7"),
                (3, 7): Symbol("z_3_7"),
                (4, 7): Symbol("z_4_7"),
                (5, 7): Symbol("z_5_7"),
                (6, 7): Symbol("z_6_7"),
            },
        )
    ],
)
def test_setup_binaries(m, exp_m, exp_p, exp_q, exp_z):
    preprocessing = Preprocessing(m)
    m = preprocessing.m
    p = preprocessing.p
    q = preprocessing.q
    z = preprocessing.z
    assert m == exp_m
    assert p == exp_p
    assert q == exp_q
    assert z == exp_z


@pytest.mark.parametrize(
    "m, exp_z, exp_clauses",
    [
        (
            143,
            {
                (2, 3): Symbol("z_2_3"),
                (3, 4): Symbol("z_3_4"),
                (3, 5): Symbol("z_3_5"),
                (4, 5): Symbol("z_4_5"),
                (4, 6): Symbol("z_4_6"),
                (5, 6): Symbol("z_5_6"),
                (5, 7): Symbol("z_5_7"),
                (6, 7): Symbol("z_6_7"),
            },
            [
                Symbol("p_1") + Symbol("q_1") - 1,
                Symbol("p_2")
                + Symbol("p_1") * Symbol("q_1")
                + Symbol("q_2")
                - 2 * Symbol("z_2_3")
                - 1,
                Symbol("p_3")
                + Symbol("p_2") * Symbol("q_1")
                + Symbol("p_1") * Symbol("q_2")
                + Symbol("q_3")
                + Symbol("z_2_3")
                - 2 * Symbol("z_3_4")
                - 4 * Symbol("z_3_5")
                - 1,
                Symbol("p_4")
                + Symbol("p_3") * Symbol("q_1")
                + Symbol("p_2") * Symbol("q_2")
                + Symbol("p_1") * Symbol("q_3")
                + Symbol("z_3_4")
                - 2 * Symbol("z_4_5")
                - 4 * Symbol("z_4_6"),
                Symbol("p_5")
                + Symbol("p_4") * Symbol("q_1")
                + Symbol("p_3") * Symbol("q_2")
                + Symbol("p_2") * Symbol("q_3")
                + Symbol("z_4_5")
                + Symbol("z_3_5")
                - 2 * Symbol("z_5_6")
                - 4 * Symbol("z_5_7"),
                Symbol("p_6")
                + Symbol("p_5") * Symbol("q_1")
                + Symbol("p_4") * Symbol("q_2")
                + Symbol("p_3") * Symbol("q_3")
                + Symbol("z_5_6")
                + Symbol("z_4_6")
                - 2 * Symbol("z_6_7"),
                Symbol("p_7")
                + Symbol("p_6") * Symbol("q_1")
                + Symbol("p_5") * Symbol("q_2")
                + Symbol("p_4") * Symbol("q_3")
                + Symbol("z_6_7")
                + Symbol("z_5_7")
                - 1,
                Symbol("p_7") * Symbol("q_1")
                + Symbol("p_6") * Symbol("q_2")
                + Symbol("p_5") * Symbol("q_3"),
                Symbol("p_7") * Symbol("q_2") + Symbol("p_6") * Symbol("q_3"),
                Symbol("p_7") * Symbol("q_3"),
            ],
        )
    ],
)
def test_create_clauses(m, exp_z, exp_clauses):
    preprocessing = Preprocessing(m)
    clauses = preprocessing.create_clauses()
    z = preprocessing.z
    clauses = preprocessing.clauses
    assert z == exp_z
    assert clauses == exp_clauses


@pytest.mark.parametrize(
    "clause, exp_known_terms",
    [
        (   
            Symbol("p_1") + Symbol("q_1") - 1 - 2 * Symbol("z_1_2"), 
            {Symbol("z_1_2"): 0}
        ),
        (   
            Symbol("p_2") + Symbol("q_2") - 2 * Symbol("z_2_3") - 1, 
            {Symbol("z_2_3"): 0}
        ),
        (   
            Symbol("p_1") + Symbol("q_1") - 1 - 2 * Symbol("z_1_2") - 4 * Symbol("z_1_3"), 
            {Symbol("z_1_2"): 0, Symbol("z_1_3"): 0}
        ),
        (   
            Symbol("p_1") + Symbol("q_1") - 1 - 3 * Symbol("z_1_2") * Symbol("z_1_3"), 
            {Symbol("z_1_2") * Symbol("z_1_3"): 0}
        ),
        (   
            Symbol("p_1") + Symbol("q_1") - 1 - 1 * Symbol("z_1_2"), 
            {}
        ),
        (   
            Symbol("p_1") + Symbol("q_1") - 1 - Symbol("z_1_2"), 
            {}
        ),
        (   
            Symbol("p_1") + Symbol("q_1") - 1 + 2 * Symbol("z_1_2"), 
            {}
        ),
        (   
            Symbol("q_2**2") - Symbol("q_2"), 
            {}
        ),
        (   
            Symbol("q_2*q_2") - Symbol("q_2"), 
            {}
        ),
        (   
            Symbol("q_2*q_1") - Symbol("q_2"), 
            {}
        ),
        (   
            Symbol("q_2**2") - Symbol("q_1"), 
            {}
        ),
    ],
)
def test_trivial_relation_2(clause, exp_known_terms):
    preprocessing = Preprocessing(0)
    known_terms = preprocessing.trivial_relation_2(clause)
    assert known_terms == exp_known_terms

@pytest.mark.parametrize(
    "clause, exp_known_terms",
    [
        (   
            Symbol("p_2") + Symbol("q_2") - 2*Symbol("z_2_3"),
            {Symbol("p_2"): Symbol("q_2"), Symbol("z_2_3"): Symbol("q_2")}
        ),
    ]
)
def test_trivial_relation_3(clause,  exp_known_terms):
    preprocessing = Preprocessing(0)
    preprocessing.clauses.append(clause)
    preprocessing.trivial_relation_3(0)
    known_terms = preprocessing.known_terms
    print(exp_known_terms)
    assert known_terms == exp_known_terms
