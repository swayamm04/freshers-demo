import qrcode
from PIL import Image
import os

# -------------------------------------
# SETTINGS
# -------------------------------------
logo_path = "logo.png"                      # Your logo file
output_folder = "colored_qr_codes"          # Output folder
qr_color = "#0047AB"                        # QR foreground color
bg_color = "#FFFFFF"                        # QR background color
qr_box_size = 10
qr_border = 4
logo_size_ratio = 4                         # Lower = bigger logo

# Create folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Load the logo
logo = Image.open(logo_path).convert("RGBA")

# -------------------------------------
# GENERATE QR CODES (AI-01 → AI-69)
# -------------------------------------
for i in range(1, 70):
    id_code = f"AI-{i:02d}"

    # FULL TEXT inside QR
    text = (
        f"{id_code}\n"
        f"Nimma na nodok nav bandidvii, Nammanna nodok niv baralvaa??."
    )

    save_path = os.path.join(output_folder, f"{id_code}.png")

    # Create QR object
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction for logo
        box_size=qr_box_size,
        border=qr_border,
    )
    qr.add_data(text)
    qr.make(fit=True)

    # Create colored QR image
    qr_img = qr.make_image(
        fill_color=qr_color,
        back_color=bg_color
    ).convert("RGBA")

    # Resize logo for center placement
    qr_w, qr_h = qr_img.size
    logo_size = qr_w // logo_size_ratio
    resized_logo = logo.resize((logo_size, logo_size), Image.LANCZOS)

    # Position logo at center
    pos = ((qr_w - logo_size) // 2, (qr_h - logo_size) // 2)
    qr_img.paste(resized_logo, pos, mask=resized_logo)

    # Save final QR code
    qr_img.save(save_path)
    print(f"Saved: {save_path}")

print("\nAll QR codes generated successfully with full invitation message!")
