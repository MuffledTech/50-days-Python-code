import qrcode
data = input("Enter the link or text you want to generate a QR code for: ")

qr = qrcode.QRCode(
    version=2,
    box_size=20,
    border=5,
)

qr.add_data(data)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
img.show() #To show the QR code in a dialog box
img.save("qrcode.png") # To save the QR code as an image file