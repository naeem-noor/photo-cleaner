<div align="center">

# 📸 Photo Metadata Cleaner

**Share the moment, not your location.**

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Offline](https://img.shields.io/badge/Runs-100%25%20offline-brightgreen)

</div>

---

## 🤔 Why?
A photo can carry hidden details: **where** you took it, **when**, and **which device** you used.
This tool shows you what it finds, then saves a clean copy.

## ✨ Features
- 🔍 Reveals GPS location, date and camera details
- 🧹 Saves a copy without that metadata
- 🛡️ Never changes your original
- 🔒 No uploads, no tracking
- 🔄 Keeps photos the right way up

## 🚀 Quick start
Requires Python 3.8 or newer.

```bash
pip install -r requirements.txt
python photo_cleaner.py
```

Pick your photos in the window that opens. Or name them directly:

```bash
python photo_cleaner.py holiday.jpg selfie.png
```

## 👀 Example output
```text
holiday.jpg
  Make: TestCam
  WARNING, GPS location: 31.50000, 74.33333
  Saved clean copy: holiday_clean.jpg
```

## ⚠️ Know the limits
| It can't... | So you should... |
|---|---|
| Hide faces, signs, ID cards or screens | Check the picture itself |
| Read HEIC files | Convert to JPG first |
| Clean animated images | Use still images |
| Keep JPG/WebP pixels exactly | Keep your original |

The colour profile is kept so colours stay accurate.

## 🤝 Contributing
Ideas, bug reports and pull requests are welcome. If this helped you, leave a ⭐

## 📄 License
[MIT](LICENSE)
