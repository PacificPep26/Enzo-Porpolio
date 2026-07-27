"""
Tao QR code dieu huong ve trang landing page Pacific Peptide Sciences
(hosted tren Vercel). Quet ma se mo thang trang web, khong phai vCard.

Cai dat thu vien can thiet:
    pip install qrcode[pil]
"""

import qrcode
from qrcode.constants import ERROR_CORRECT_H

# ---- URL trang landing page ----
url = "https://enzo-porpolio.vercel.app/"

qr = qrcode.QRCode(
    version=None,
    error_correction=ERROR_CORRECT_H,
    box_size=12,
    border=4,
)
qr.add_data(url)
qr.make(fit=True)

# Mau xanh chu dao tren nen den (giong logo Pacific Peptide Sciences)
img = qr.make_image(fill_color="#3fc9e8", back_color="#0a0a0a")
img.save("pacific_peptide_qr.png")

print("Da tao xong file: pacific_peptide_qr.png")
