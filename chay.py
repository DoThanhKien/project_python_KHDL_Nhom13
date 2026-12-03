"""Diem vao du an; hien chi khoi tao cau truc thu muc."""
import argparse
from pathlib import Path


def main() -> int:
    """Doc tham so va thong bao trang thai bo khung."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--giai-doan', choices=[
        'nap', 'lam-sach', 'phan-tich', 'bieu-do', 'tat-ca'
    ], default='tat-ca')
    parser.add_argument('--cau-hinh', default='cau_hinh.yaml')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    for folder in ['data/raw', 'data/external', 'data/interim', 'data/processed',
                   'ket_qua/hinh', 'ket_qua/bang']:
        (root / folder).mkdir(parents=True, exist_ok=True)
    print(f'[chua trien khai] {args.giai_doan}: can bo sung de tai va du lieu.')
    return 1


if __name__ == '__main__':
    raise SystemExit(main())
