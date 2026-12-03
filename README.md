# Phan tich gia xe cu va gia xe moi tai Viet Nam nam 2026

## Cau hoi phan tich
Nhom 13. De tai: Phân tích chênh lệch giá rao xe cũ so với giá xe mới tham chiếu theo dòng xe và tuổi xe tại Việt Nam năm 2026.

CHUA DIEN: ma lop va cau hoi phan tich dinh luong cu the. Day la bo khung thu muc, chua phai do an hoan chinh.

## Nguon du lieu
Nguon xe cu do thanh vien cung cap: `data/raw/nguon_xe_cu.csv`.
- Dinh dang CSV, ma hoa UTF-8 (doc bang utf-8-sig), phan cach bang dau phay.
- 27.763 dong du lieu, 3 cot; kich thuoc 17.174.921 byte.
- Cot goc: `Đường dẫn`, `Mô tả`, `Ngày đăng và lượt xem`.
- SHA-256: `2c3cf2e43e0b3df53a6a86ba0838a54e9d1a0f89ad498ba20505bc1c00803c13`.
- Chua xac minh URL nguon goc, giay phep va cach thu thap; can bo sung.
- Khi tai kho ve, lay tep goc tu thanh vien va dat dung duong dan tren.
- Can bo sung nguon gia xe moi tham chieu de hop nhat theo de tai.

File duoc giu nguyen; chua lam sach, chua trich xuat gia/thuoc tinh xe,
chua kiem tra noi dung mo ta co thong tin dinh danh ca nhan hay khong.
Du lieu goc dat trong data/raw/, bang tra cuu trong data/external/; khong commit data/.

## Cach chay
Bo khung chua co pipeline phan tich. Cac lenh du kien sau khi trien khai:

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python chay.py --giai-doan tat-ca --cau-hinh cau_hinh.yaml
.venv/Scripts/python -m pytest -q
```

Hien tai chay.py tao lai cac thu muc data/ va ket_qua/ bi Git bo qua,
roi thoat ma 1 de bao chua trien khai; khong sinh ket qua gia.

## Cau truc thu muc
```text
.
|-- README.md
|-- PHAN_CONG.md
|-- requirements.txt
|-- cau_hinh.yaml
|-- chay.py
|-- .gitignore
|-- data/{raw,external,interim,processed}/
|-- src/phan_tich_du_lieu/
|   |-- __init__.py
|   |-- cau_hinh.py
|   |-- lop_co_so.py
|   |-- nap.py
|   |-- lam_sach.py
|   |-- phan_tich.py
|   `-- bieu_do.py
|-- tests/
|   |-- du_lieu_mau/
|   |-- test_nap.py
|   |-- test_lam_sach.py
|   |-- test_phan_tich.py
|   `-- test_bieu_do.py
|-- notebooks/1.0-khao-sat-ban-dau.ipynb
|-- ket_qua/{hinh,bang}/
`-- tai_lieu/tu_dien_du_lieu.md
```

Can bo sung tai_lieu/BAO_CAO.pdf (8-12 trang khong ke bia va phu luc),
tai_lieu/SLIDE.pdf (10-12 trang) khi co noi dung that.
ket_qua/tom_tat.json va ket_qua/nhat_ky.log phai do chuong trinh sinh ra.
Git khong luu thu muc rong; .gitkeep giu tests/du_lieu_mau/.
Khi nop: bo sung DUONG_DAN_KHO.txt va nen dung ten MTH10605_<ma lop>_Nhom<NN>.zip,
kem .git, du lieu va ket qua theo muc 7.

## Danh sach lop
Chua trien khai lop; cap nhat bang theo ma that.

| Ten lop | Tep chua no | Trach nhiem |
| --- | --- | --- |

Can it nhat 4 lop; lop truu tuong co 2 lop con, quan he chua,
2 phuong thuc dac biet, property, staticmethod/classmethod va ngoai le rieng.
Xuat dung 6 ham: nap_du_lieu, lam_sach, thong_ke_lam_sach, tong_hop,
tra_loi_cau_hoi, ve_bieu_do theo chu ky muc 5.2.

## Quyet dinh lam sach du lieu
| Khuyet tat gap phai | Cach xu ly | Ly do chon cach do |
| --- | --- | --- |

CHUA DIEN sau khi khao sat du lieu. Can it nhat 12 kiem thu, gom bang rong,
thieu cot, cot toan gia tri thieu va kiem thu bat bien.

## Ket qua chinh
Chua co ket qua. Khong dien so lieu khi chua chay phan tich.

## Moi truong
Chua thiet lap moi truong chay do an. Dien phien ban Python va he dieu hanh da kiem thu.
requirements.txt phai duoc sinh bang pip freeze trong moi truong ao va ghim ==.
Kho GitHub can de rieng tu, duoi 50 MB; cap quyen doc cho giang vien.
Moi thanh vien tu tao commit that theo tien do; khong tao lich su gia.
