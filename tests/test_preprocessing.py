import pytest
from vqf.preprocessing import setup_binaries


@pytest.mark.parametrize(
    "m, exp_m_dict, exp_p_dict, exp_q_dict, exp_z_dict", 
    [
        143, 
        {0: 1, 1: 1, 2: 1, 3: 1, 4: 0, 5: 0, 6: 0, 7: 1},
        {0: 1, 1: 'p_1', 2: 'p_2', 3: 1},
        {0: 1, 1: 'q_1', 2: 'q_2', 3: 1},
        {(1, 2): 'z_1_2', (2, 3): 'z_2_3', (2, 4): 'z_2_4', (, ): 'z_', (, ): 'z_', }
    ]
)
def test_setup_binaries(m, exp_m_dict, exp_p_dict, exp_q_dict, exp_z_dict):
    assert setup_binaries(m) == (exp_m_dict, exp_p_dict, exp