from pathlib import Path
import ast

path = Path("RoyalRepairShop_DeviceReplacement.py")
source = path.read_text(encoding="utf-8")

replacements = [
    ('APP_VERSION = "0.2"  # نسخه‌ای که به کاربر نمایش داده می‌شود',
     'APP_VERSION = "5.0.5"  # نسخه‌ای که به کاربر نمایش داده می‌شود'),
    ('UPDATE_VERSION = "1.3.4"  # نسخه داخلی و پیوسته برای مقایسه آپدیت‌ها',
     'UPDATE_VERSION = "5.0.5"  # نسخه داخلی و پیوسته برای مقایسه آپدیت‌ها'),
    ('https://raw.githubusercontent.com/asheghankoohestan-byte/royal-repair-shop/main/version.json?v=1.3.4',
     'https://raw.githubusercontent.com/asheghankoohestan-byte/RoyalRepairv4/main/version.json?v=5.0.5'),
    ('        filename = str(manifest.get("file", "")).strip()\n'
     '        expected_hash = str(manifest.get("sha256", "")).strip().lower()\n'
     '        download_url = str(manifest.get("url", "")).strip()',
     '        architectures = manifest.get("architectures", {})\n'
     '        architecture_key = "x64" if sys.maxsize > 2**32 else "x86"\n'
     '        architecture_info = architectures.get(architecture_key, {}) if isinstance(architectures, dict) else {}\n'
     '        if not isinstance(architecture_info, dict):\n'
     '            architecture_info = {}\n'
     '        filename = str(architecture_info.get("file") or manifest.get("file", "")).strip()\n'
     '        expected_hash = str(architecture_info.get("sha256") or manifest.get("sha256", "")).strip().lower()\n'
     '        download_url = str(architecture_info.get("url") or manifest.get("url", "")).strip()'),
    ('    login.geometry("360x285")', '    login.geometry("360x305")'),
    ('    _lw, _lh = 360, 285', '    _lw, _lh = 360, 305'),
    ('             bg="#eef3fa", fg="#53657d", font=(default_font, 9, "bold")).pack(pady=(0, 9))',
     '             bg="#eef3fa", fg="#53657d", font=(default_font, 9, "bold")).pack(pady=(0, 5))\n'
     '    tk.Label(login, text=f"نسخه برنامه: {APP_VERSION}",\n'
     '             bg="#eef3fa", fg="#355b85", font=(default_font, 8, "bold")).pack(pady=(0, 5))')
]

for old, new in replacements:
    if old not in source:
        raise SystemExit("Expected source section was not found; refusing to build.")
    source = source.replace(old, new, 1)

ast.parse(source)
if 'APP_VERSION = "5.0.5"' not in source or 'UPDATE_VERSION = "5.0.5"' not in source:
    raise SystemExit("Version patch validation failed.")

path.write_text(source, encoding="utf-8")
print("Prepared source version 5.0.5; syntax check passed.")
