"""
Tao QR code chua thong tin lien he Pacific Peptide Sciences.
Quet ma se hien thi vCard (luu truc tiep vao danh ba dien thoai).

Cai dat thu vien can thiet:
    pip install qrcode[pil]
"""

import qrcode
from qrcode.constants import ERROR_CORRECT_H

# ---- Thong tin lien he ----
vcard = """BEGIN:VCARD
VERSION:3.0
N:Nguyen;Enzo;Q.;;
FN:Enzo Q. Nguyen
ORG:Pacific Peptide Sciences
TEL;TYPE=CELL:+84828008881
TEL;TYPE=CELL:+19728101899
EMAIL:enzo@regenxlabs.bio
EMAIL:tqn8886@gmail.com
URL:https://www.regenxlabs.bio
URL:https://www.pacificpep.com
X-SOCIALPROFILE;TYPE=instagram:https://www.instagram.com/tay108?igsh=MjBycjJxOGtpcHR1&utm_source=qr
X-SOCIALPROFILE;TYPE=facebook:https://www.facebook.com/share/1DLD77brd2/?mibextid=wwXIfr
END:VCARD"""

qr = qrcode.QRCode(
    version=None,
    error_correction=ERROR_CORRECT_H,
    box_size=12,
    border=4,
)
qr.add_data(vcard)
qr.make(fit=True)

# Mau xanh chu dao tren nen den (giong logo Pacific Peptide Sciences)
img = qr.make_image(fill_color="#3fc9e8", back_color="#0a0a0a")
img.save("pacific_peptide_qr.png")

print("Da tao xong file: pacific_peptide_qr.png")
