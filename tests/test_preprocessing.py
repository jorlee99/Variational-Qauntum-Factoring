import pytest
from sympy import Symbol
from vqf.preprocessing import (
    setup_binaries,
    create_clauses
)


@pytest.mark.parametrize(
    "m, exp_m_dict, exp_p_dict, exp_q_dict, exp_z_dict", 
    [
        (
            143, 
            {0: 1, 1: 1, 2: 1, 3: 1, 4: 0, 5: 0, 6: 0, 7: 1},
            {0: 1, 1: Symbol('p_1'), 2: Symbol('p_2'), 3: Symbol('p_3'), 4: Symbol('p_4'), 5: Symbol('p_5'), 6: Symbol('p_6'), 7: Symbol('p_7')},
            {0: 1, 1: Symbol('q_1'), 2: Symbol('q_2'), 3: Symbol('q_3')},
            {
                (1, 2): Symbol('z_1_2'), 
                (1, 3): Symbol('z_1_3'), (2, 3): Symbol('z_2_3'), 
                (1, 4): Symbol('z_1_4'), (2, 4): Symbol('z_2_4'), (3, 4): Symbol('z_3_4'), 
                (1, 5): Symbol('z_1_5'), (2, 5): Symbol('z_2_5'), (3, 5): Symbol('z_3_5'), (4, 5): Symbol('z_4_5'), 
                (1, 6): Symbol('z_1_6'), (2, 6): Symbol('z_2_6'), (3, 6): Symbol('z_3_6'), (4, 6): Symbol('z_4_6'), (5, 6): Symbol('z_5_6'), 
                (1, 7): Symbol('z_1_7'), (2, 7): Symbol('z_2_7'), (3, 7): Symbol('z_3_7'), (4, 7): Symbol('z_4_7'), (5, 7): Symbol('z_5_7'), (6, 7): Symbol('z_6_7')
            }
        )
    ]
)
def test_setup_binaries(m, exp_m_dict, exp_p_dict, exp_q_dict, exp_z_dict):
    m_dict, p_dict, q_dict, z_dict = setup_binaries(m)
    assert m_dict == exp_m_dict
    assert p_dict == exp_p_dict
    assert q_dict == exp_q_dict
    assert z_dict == exp_z_dict


@pytest.mark.parametrize(
    "m_dict, p_dict, q_dict, z_dict, exp_clauses", 
    [
        (
            {0: 1, 1: 1, 2: 1, 3: 1, 4: 0, 5: 0, 6: 0, 7: 1},
            {0: 1, 1: Symbol('p_1'), 2: Symbol('p_2'), 3: Symbol('p_3'), 4: Symbol('p_4'), 5: Symbol('p_5'), 6: Symbol('p_6'), 7: Symbol('p_7')},
            {0: 1, 1: Symbol('q_1'), 2: Symbol('q_2'), 3: Symbol('q_3')},
            {
                (1, 2): Symbol('z_1_2'), 
                (1, 3): Symbol('z_1_3'), (2, 3): Symbol('z_2_3'), 
                (1, 4): Symbol('z_1_4'), (2, 4): Symbol('z_2_4'), (3, 4): Symbol('z_3_4'), 
                (1, 5): Symbol('z_1_5'), (2, 5): Symbol('z_2_5'), (3, 5): Symbol('z_3_5'), (4, 5): Symbol('z_4_5'), 
                (1, 6): Symbol('z_1_6'), (2, 6): Symbol('z_2_6'), (3, 6): Symbol('z_3_6'), (4, 6): Symbol('z_4_6'), (5, 6): Symbol('z_5_6'), 
                (1, 7): Symbol('z_1_7'), (2, 7): Symbol('z_2_7'), (3, 7): Symbol('z_3_7'), (4, 7): Symbol('z_4_7'), (5, 7): Symbol('z_5_7'), (6, 7): Symbol('z_6_7')
            },
            [
                # Hand derived
                Symbol('p_1') + Symbol('q_1') - 1,
                Symbol('p_2') + Symbol('p_1') * Symbol('q_1') + Symbol('q_2') - 2 * Symbol('z_2_3') - 1,
                Symbol('p_3') + Symbol('p_2') * Symbol('q_1') + Symbol('p_1') * Symbol('q_2') + Symbol('q_3') + Symbol('z_2_3') - 2 * Symbol('z_3_4') - 4 * Symbol('z_3_5') - 1,
                Symbol('p_4') + Symbol('p_3') * Symbol('q_1') + Symbol('p_2') * Symbol('q_2') + Symbol('p_1') * Symbol('q_3') + Symbol('z_3_4') - 2 * Symbol('z_4_5') - 4 * Symbol('z_4_6'),
                Symbol('p_5') + Symbol('p_4') * Symbol('q_1') + Symbol('p_3') * Symbol('q_2') + Symbol('p_2') * Symbol('q_3') + Symbol('z_4_5') + Symbol('z_3_5') - 2 * Symbol('z_5_6') - 4 * Symbol('z_5_7'),
                Symbol('p_6') + Symbol('p_5') * Symbol('q_1') + Symbol('p_4') * Symbol('q_2') + Symbol('p_3') * Symbol('q_3') + Symbol('z_5_6') + Symbol('z_4_6') - 2 * Symbol('z_6_7'),
                Symbol('p_7') + Symbol('p_6') * Symbol('q_1') + Symbol('p_5') * Symbol('q_2') + Symbol('p_4') * Symbol('q_3') + Symbol('z_6_7') + Symbol('z_5_7') - 1,
                # Others (by pattern)
                Symbol('p_7') * Symbol('q_1') + Symbol('p_6') * Symbol('q_2') + Symbol('p_5') * Symbol('q_3'),
                Symbol('p_7') * Symbol('q_2') + Symbol('p_6') * Symbol('q_3'),
                Symbol('p_7') * Symbol('q_3')
            ]
        )
    ]
)
def test_create_clauses(m_dict, p_dict, q_dict, z_dict, exp_clauses):
    clause_equations = create_clauses(m_dict, p_dict, q_dict, z_dict)
    assert clause_equations == exp_clauses
