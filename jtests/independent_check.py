"""Behavioral study of a second, independent reference. No change to the FPGA."""
from mission import test

def screen(command, independent):
    if independent not in (1, 2, 3) or independent != command:
        return 0
    return command

if __name__ == '__main__':
    _, rows = test('common')
    wrong = sum(bool(c) and c != target for _,target,c,*_ in rows)
    # The target is simulation ground truth used as an ideal second input.
    held = sum(bool(c) and not screen(c,target) for _,target,c,*_ in rows)
    assert wrong == held == 50
    assert all(screen(c, None) == 0 for c in range(4))
    assert all(screen(c,c) == c for c in range(4))
    assert screen(3,3) == 3  # correlated false data can still pass
    print('Ideal second reference blocked 50 wrong commands in the model only.')
