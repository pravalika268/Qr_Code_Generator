import qrcode
from PIL import Image
qr=qrcode.QRCode(version=1,error_correction=qrcode.constants.H,box_size=10,border=4,)
qr.add_data("https://github.com/pravalika268")
qr.make(fit=True)
img=qr.make_image(fill_color="red",back_color="blue")
img.save("Pravalika Github Profile.png")