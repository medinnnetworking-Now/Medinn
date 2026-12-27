"""Make a QR code for Medinn Print and check that it scans.
Usage:
  python3 editorial/system/qr.py make "https://link" out.png   # dark ink on white, error correction M
  python3 editorial/system/qr.py check file.png [more.png ...]  # decodes every QR found in each image
Needs: pip install qrcode opencv-python-headless
"""
import sys

def make(url, out):
    import qrcode
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=20, border=1)
    q.add_data(url); q.make(fit=True)
    q.make_image(fill_color='#0B1630', back_color='white').save(out)
    ok = check(out)
    print('made', out, 'scans' if ok == url else 'DOES NOT SCAN')

def check(path):
    import cv2
    d, _, _ = cv2.QRCodeDetector().detectAndDecode(cv2.imread(path))
    return d

if __name__ == '__main__':
    if len(sys.argv) >= 4 and sys.argv[1] == 'make':
        make(sys.argv[2], sys.argv[3])
    elif len(sys.argv) >= 3 and sys.argv[1] == 'check':
        for f in sys.argv[2:]:
            d = check(f); print(f, '->', d or 'NO QR DECODED')
    else:
        print(__doc__)
