import qrcode

qr = qrcode.make("https://neilwhart.github.io/Boss-Kebabs/")
qr.save("boss_kebabs_qr.png")
print("QR code saved!")
