# Computer Vision Workshop Series — Comprehensive Lab Manual (TH / EN)

---

Live Preview: [https://cv-basics-starter-code-n26s.vercel.app](https://cv-basics-starter-code-n26s.vercel.app/)

## ภาษาไทย (Thai Lab Manual)

### ภาพรวมโครงสร้างไฟล์ในแพ็กเกจ (Package Structure)

```text
cv_workshop_series/
├── index.html                                    # หน้าหลักของหลักสูตร (เปิดใช้งานแบบ Offline ได้ทันที)
├── session1.html                                 # Session 1: Setup & Computer Vision Basics
├── session2.html                                 # Session 2: Image Processing & Object Detection
├── session3.html                                 # Session 3: Advanced Vision & Automation
├── session4.html                                 # Session 4: Final Project & Showcase
├── README.md                                     # คู่มือปฏิบัติการ 2 ภาษาฉบับสมบูรณ์
└── starter_code/
    ├── requirements.txt                          # รายการไลบรารีพื้นฐาน
    ├── boilerplate.py                            # โครงโค้ดกลางสำหรับเปิดกล้อง 640x480 + วัด FPS
    ├── session1_lab1_image.py                    # เฉลย Session 1: โหลดภาพ ตัด ROI และบันทึก Grayscale
    ├── session1_lab2_webcam.py                   # เฉลย Session 1: เปิดกล้อง Webcam พร้อม try-finally
    ├── session2_lab1_contours.py                 # เฉลย Session 2 Lab 1: Drawing + Canny + findContours
    ├── session2_lab2_motion.py                   # เฉลย Session 2 Lab 2: Motion Detection (absdiff)
    ├── session2_lab3_face.py                     # เฉลย Session 2 Lab 3: Haar Cascade Face + Eye Detection
    ├── session3_lab1_ocr.py                      # เฉลย Session 3 Lab 1: Tesseract OCR + Preprocessing
    ├── session3_lab2_hand_pinch.py               # เฉลย Session 3 Lab 2: MediaPipe 21 Landmarks + Pinch
    ├── project_a_gesture_control/main.py         # โค้ดเต็ม Project A: Hand Skeleton Gesture Control
    ├── project_b_face_attendance/main_dlib.py    # โค้ดเต็ม Project B (Option A: face_recognition dlib)
    ├── project_b_face_attendance/main_lbph.py    # โค้ดเต็ม Project B (Option B: OpenCV LBPH)
    └── project_c_license_plate_ocr/main.py       # โค้ดเต็ม Project C: License Plate OCR (ALPR)
```

---

### ซอฟต์แวร์ที่ต้องดาวน์โหลดเพิ่มเติม, การเลือก LTS, Environment PATH และ Global vs Local Environment

#### 1. รายการซอฟต์แวร์ที่ต้องดาวน์โหลด (ไปที่ไหน และเลือกตัวไหน)

| ซอฟต์แวร์                | ลิงก์ดาวน์โหลดทางการ                            | เวอร์ชัน / ตัวติดตั้งที่ควรเลือก                                                                                                                                                          | การใช้งานในหลักสูตร                                             |
| :----------------------- | :---------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------- |
| **Python**               | `https://www.python.org/downloads/`             | **Python 3.11 หรือ 3.12 (Stable)** — บน Windows ต้องติ๊ก **Add python.exe to PATH**                                                                                                       | ภาษาหลักสำหรับ OpenCV, MediaPipe, NumPy และทุกปฏิบัติการ        |
| **VSCode**               | `https://code.visualstudio.com/`                | Windows: User Installer (x64) พร้อมติ๊ก **Add to PATH** / macOS: Universal / Linux: `.deb`                                                                                                | Editor หลักสำหรับ Python, HTML/CSS/JS และ Terminal              |
| **Git / Git Bash**       | `https://git-scm.com/downloads`                 | Standalone Installer (64-bit) — บน Windows จะติดตั้ง **Git Bash** มาให้พร้อมกัน                                                                                                           | จัดการ Git (`commit`/`push`) และรันคำสั่งแบบ Unix บน Windows    |
| **Tesseract-OCR**        | `https://github.com/UB-Mannheim/tesseract/wiki` | Windows: 64-bit installer (ติ๊กภาษา `Thai` เพิ่มใน Additional language data) / macOS: `brew install tesseract tesseract-lang` / Linux: `sudo apt install tesseract-ocr tesseract-ocr-tha` | จำเป็นสำหรับ Session 3 (OCR) และ Project C (License Plate ALPR) |
| **Node.js (แนะนำเสริม)** | `https://nodejs.org/`                           | เลือก **LTS (Long-Term Support)** เสมอ แทนเวอร์ชัน Current                                                                                                                                | ตรวจสอบไวยากรณ์ JS และต่อยอดสร้าง Web App / เครื่องมือ Dev      |

#### 2. ทำไมต้องเลือก LTS หรือเวอร์ชันเสถียร (Stable)?

- **LTS (Long-Term Support)** คือรุ่นที่ได้รับการสนับสนุนแก้บั๊กและช่องโหว่ความปลอดภัยระยะยาว โดยไม่เปลี่ยนแปลง API กะทันหัน
- สำหรับ Python Computer Vision ควรเลือก **Python 3.11 หรือ 3.12 (Stable)** แทนรุ่นใหม่ล่าสุดที่เพิ่งเปิดตัว เพราะไลบรารีอย่าง `opencv-python`, `mediapipe`, และ `dlib` จะออกไฟล์ติดตั้งสำเร็จรูป (Pre-built Wheel) ให้รุ่นเสถียรก่อน ช่วยหลีกเลี่ยงปัญหาติดตั้งไม่ผ่านหรือต้องคอมไพล์ C++ เอง

#### 3. ต้องตั้งค่า Environment PATH ไหม และทำเพื่ออะไร?

- **ต้องตั้งค่า** (ติ๊ก `Add to PATH` ระหว่างติดตั้ง Python/VSCode และเพิ่ม `C:\Program Files\Tesseract-OCR` ใน System Environment Variables บน Windows)
- **ทำเพื่ออะไร**: `PATH` คือรายชื่อโฟลเดอร์ที่ระบบปฏิบัติการจะค้นหาเมื่อเราพิมพ์คำสั่งสั้นๆ เช่น `python`, `pip`, `git`, `code` หรือ `tesseract` ใน Terminal หากไม่ตั้งค่า `PATH` ระบบจะแจ้งข้อผิดพลาด `'python' is not recognized` หรือ `command not found`

#### 4. Global Environment vs Local Environment (`venv`) และการจัดการเมื่อใช้ OS และเครื่องมือ AI ต่างกัน

- **Global Environment**: สภาพแวดล้อม Python หลักของทั้งเครื่อง หากติดตั้งไลบรารีของทุกโปรเจกต์รวมไว้ที่เดียว โปรเจกต์เก่ากับโปรเจกต์ใหม่อาจเกิดเวอร์ชันชนกัน (Dependency Conflict) จนพังทั้งคู่
- **Local Environment (`venv`)**: กล่องจำลองที่แยก Python และไลบรารีของแต่ละโปรเจกต์ออกจากกันอย่างสมบูรณ์ ลบโฟลเดอร์ทิ้งได้โดยไม่กระทบเครื่องหลัก
- **แนวทางปฏิบัติเมื่อนักเรียนใช้ OS ต่างกัน และใช้ AI ช่วยเขียนโค้ด (ChatGPT, Gemini, Claude, Copilot)**:
    1. สร้าง `venv` ใหม่ในแต่ละโปรเจกต์เสมอ และ **ห้าม push โฟลเดอร์ `venv/` ขึ้น Git** (ใส่ไว้ใน `.gitignore`) เพราะไฟล์ข้างในผูกกับ OS (Windows `Scripts/` ใช้บน macOS/Linux `bin/` ไม่ได้)
    2. แชร์รายการไลบรารีผ่านไฟล์ `requirements.txt` (`pip freeze > requirements.txt` / `pip install -r requirements.txt`)
    3. ทุกครั้งที่คัดลอกคำสั่งจาก AI มาวาง ให้ตรวจสอบว่ามี `(venv)` นำหน้า Terminal เสมอก่อนรัน `pip install` และปรับคำสั่งให้ตรงกับ Shell ของเครื่องตัวเอง

#### 5. VSCode Extensions ที่แนะนำสำหรับโปรเจกต์นี้

- **Python & Computer Vision**:
    - **Python** (`ms-python.python`) — รัน ดีบัก และเลือก `venv` Interpreter อัตโนมัติ
    - **Pylance** (`ms-python.vscode-pylance`) — IntelliSense และตรวจสอบชนิดข้อมูลสำหรับ OpenCV/NumPy
    - **Ruff** (`charliermarsh.ruff`) — Python Linter & Formatter ความเร็วสูง จับ Error และจัดรูปแบบ PEP 8
    - **Python Indent** (`KevinRose.vsc-python-indent`) — จัดเยื้องบรรทัด Python อัตโนมัติ
- **HTML / CSS / JS (สำหรับพัฒนาเว็บประกอบการเรียน)**:
    - **Live Server** (`ritwickdey.LiveServer`) — เปิดไฟล์ HTML ผ่าน Localhost พร้อม Auto-Reload ทันทีเมื่อบันทึก
    - **Auto Rename Tag** (`formulahendry.auto-rename-tag`) — แก้ชื่อ HTML tag เปิดแล้ว tag ปิดเปลี่ยนตามให้อัตโนมัติ
    - **Path Intellisense** (`christian-kohler.path-intellisense`) — เดาและเติมชื่อไฟล์/Path อัตโนมัติ
    - **HTMLHint** (`HTMLHint.vscode-htmlhint`) — Linter ตรวจสอบความถูกต้องของโครงสร้าง HTML
    - **Prettier - Code formatter** (`esbenp.prettier-vscode`) — จัดฟอร์แมตโค้ด HTML, CSS, JS, Markdown
- **Productivity, Git & Documentation**:
    - **Error Lens** (`usernamehw.errorlens`) — แสดง Error/Warning ท้ายบรรทัดโค้ดทันที
    - **GitLens** (`eamodio.gitlens`) — ดูประวัติการแก้ไขโค้ด Diff และจัดการ Git ใน VSCode
    - **Markdown Preview Enhanced** (`shd101wyy.markdown-preview-enhanced`) — พรีวิว `README.md` พร้อมตารางและบล็อกโค้ดแบบเรียลไทม์

---

### คู่มือการใช้ Terminal และข้อควรระวัง (อ่านก่อนเริ่มปฏิบัติการ)

#### 1. ควรรันทีละคำสั่ง (Line-by-Line) หรือก๊อปวางทั้งบล็อกได้หรือไม่?

**คำตอบ: ควรคัดลอกและรันทีละคำสั่ง (ทีละบรรทัด) ไม่แนะนำให้ก๊อปวางทั้งบล็อกพร้อมกัน** ด้วยเหตุผลสำคัญ 4 ประการ:

1. **ป้องกันการติดตั้งลง Global Python โดยไม่รู้ตัว**: หากคำสั่ง `python -m venv venv` หรือคำสั่ง `activate` เกิด Error แล้วคุณวางคำสั่งทั้งบล็อก คำสั่ง `pip install` บรรทัดถัดไปจะยังคงรันต่อทันทีและติดตั้งไลบรารีลงเครื่องหลักแทนที่จะลงใน `venv`
2. **บริบทของ Shell เปลี่ยนหลังเรียก `activate`**: ใน Windows CMD (`activate.bat`) และบางกรณีของ PowerShell การเปิดใช้งาน `venv` จะเปลี่ยนสภาพแวดล้อมของ Shell ชั่วขณะ ทำให้บรรทัดที่ถูกวางตามหลังมาพร้อมกันอาจถูกข้ามหรือไม่ทำงานตามลำดับ
3. **รูปแบบคอมเมนต์ต่างกันในแต่ละ Shell**: บรรทัดที่ขึ้นต้นด้วย `#` จะเกิด Error ทันทีหากวางลงใน Windows CMD (ซึ่งใช้ `REM`) และในทางกลับกัน `REM` จะเกิด Error ใน Bash, Zsh และ Git Bash
4. **ตรวจสอบความสำเร็จได้ทีละขั้น**: การรันทีละคำสั่งช่วยให้ผู้เรียนสังเกตเห็นเครื่องหมาย `(venv)` ขึ้นนำหน้าบรรทัดคำสั่งก่อนเริ่มติดตั้งไลบรารีทุกครั้ง

#### 2. ตารางเปรียบเทียบ Shell, เครื่องหมาย Path (`/` vs `\`) และโฟลเดอร์ `venv`

| Shell / สภาพแวดล้อม            | เครื่องหมาย Path | คำสั่ง Python | คำสั่งเปิดใช้งาน `venv`        | หมายเหตุสำคัญ                                                                                                                                                                                           |
| :----------------------------- | :--------------: | :------------ | :----------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Bash / Zsh** (macOS / Linux) |       `/`        | `python3`     | `source venv/bin/activate`     | macOS รุ่นใหม่ใช้ Zsh เป็นค่าเริ่มต้น คำสั่งเหมือน Bash ทุกประการ                                                                                                                                       |
| **Git Bash** (Windows)         |       `/`        | `python`      | `source venv/Scripts/activate` | ใช้ `/` แบบ Linux แต่โฟลเดอร์ข้างในยังเป็น `Scripts` ตามระบบ Windows (ไม่ใช่ `bin`)                                                                                                                     |
| **PowerShell** (Windows)       |       `\`        | `python`      | `.\venv\Scripts\Activate.ps1`  | หากติดสิทธิ์ให้รัน `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` ก่อน                                                                                                                           |
| **CMD** (Windows)              |       `\`        | `python`      | `venv\Scripts\activate.bat`    | ไม่รองรับคอมเมนต์ `#` และต้องรันทีละบรรทัดเสมอ                                                                                                                                                          |
| **WSL2** (Ubuntu on Windows)   |       `/`        | `python3`     | `source venv/bin/activate`     | ใช้คำสั่งเหมือน Linux แท้ แต่เข้าถึง Webcam และหน้าต่าง `cv2.imshow()` โดยตรงไม่ได้ง่ายๆ (ต้องตั้งค่า `usbipd-win` และ WSLg) แนะนำให้ใช้ Git Bash, PowerShell หรือ CMD บน Windows โดยตรงสำหรับแล็บกล้อง |

---

### Session 1: การติดตั้งเครื่องมือ สภาพแวดล้อม (venv) และพื้นฐาน OpenCV

#### ขั้นตอนที่ 1: ติดตั้งเครื่องมือพื้นฐาน

1. ดาวน์โหลดและติดตั้ง **Visual Studio Code (VSCode)** จาก `https://code.visualstudio.com` (บน Windows ให้เลือก `Add to PATH` และ `Add "Open with Code"`)
2. ติดตั้ง **Python 3.10+** จาก `https://www.python.org` (บน Windows ให้เลือก `Add Python to PATH`)
3. ติดตั้งส่วนเสริมใน VSCode: **Python (Microsoft)**, **Pylance**, **Code Runner**, และ **Python Indent**

#### ขั้นตอนที่ 2: สร้างและเปิดใช้งาน Virtual Environment (venv)

**Bash / Zsh (macOS / Linux / WSL2)**

```bash
cd starter_code
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Git Bash (Windows)**

```bash
cd starter_code
python -m venv venv
source venv/Scripts/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**PowerShell (Windows)**

```powershell
cd starter_code
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> หมายเหตุ PowerShell: หากระบบแจ้งเตือน Execution Policy ให้รัน `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` ก่อนเปิดใช้งาน `Activate.ps1`

**Command Prompt / CMD (Windows)**

```cmd
cd starter_code
python -m venv venv
venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
```

#### ขั้นตอนที่ 3: ตรวจสอบการติดตั้ง OpenCV และรันปฏิบัติการ Session 1

**Bash / Zsh (macOS / Linux / WSL2)**

```bash
python -c "import cv2, numpy; print('OpenCV:', cv2.__version__, 'NumPy:', numpy.__version__)"
python session1_lab1_image.py
python session1_lab2_webcam.py
```

**PowerShell (Windows)**

```powershell
python -c "import cv2, numpy; print('OpenCV:', cv2.__version__, 'NumPy:', numpy.__version__)"
python session1_lab1_image.py
python session1_lab2_webcam.py
```

**Command Prompt / CMD (Windows)**

```cmd
python -c "import cv2, numpy; print('OpenCV:', cv2.__version__, 'NumPy:', numpy.__version__)"
python session1_lab1_image.py
python session1_lab2_webcam.py
```

---

### Session 2: การประมวลผลภาพและการตรวจจับวัตถุ (Image Processing & Object Detection)

ตรวจสอบให้แน่ใจว่ามีสัญลักษณ์ `(venv)` แสดงอยู่หน้าบรรทัด Terminal จากนั้นทดลองรันทั้ง 3 ปฏิบัติการ (กดปุ่ม `q` เพื่อปิดหน้าต่างกล้อง)

**Bash / Zsh (macOS / Linux / WSL2)**

```bash
python session2_lab1_contours.py
python session2_lab2_motion.py
python session2_lab3_face.py
```

**PowerShell (Windows)**

```powershell
python .\session2_lab1_contours.py
python .\session2_lab2_motion.py
python .\session2_lab3_face.py
```

**Command Prompt / CMD (Windows)**

```cmd
python session2_lab1_contours.py
python session2_lab2_motion.py
python session2_lab3_face.py
```

---

### Session 3: เทคนิคขั้นสูงและระบบอัตโนมัติ (Tesseract OCR, MediaPipe, PyAutoGUI)

#### ขั้นตอนที่ 1: ติดตั้งไลบรารีเพิ่มเติมและ Tesseract-OCR

**Bash / Zsh (macOS / Linux / WSL2)**

```bash
# macOS (Homebrew):
brew install tesseract
# Ubuntu / Debian:
sudo apt-get update && sudo apt-get install -y tesseract-ocr

# Python libraries inside venv:
pip install pytesseract imutils mediapipe pyautogui
```

**PowerShell (Windows)**

```powershell
# 1. ดาวน์โหลดและติดตั้ง Tesseract-OCR จาก https://github.com/UB-Mannheim/tesseract/wiki
# 2. ติดตั้ง Python libraries ภายใน venv:
pip install pytesseract imutils mediapipe pyautogui
```

**Command Prompt / CMD (Windows)**

```cmd
REM 1. ดาวน์โหลดและติดตั้ง Tesseract-OCR จาก https://github.com/UB-Mannheim/tesseract/wiki
REM 2. ติดตั้ง Python libraries ภายใน venv:
pip install pytesseract imutils mediapipe pyautogui
```

#### ขั้นตอนที่ 2: รันปฏิบัติการ Session 3

**Bash / Zsh (macOS / Linux / WSL2)**

```bash
python session3_lab1_ocr.py
python session3_lab2_hand_pinch.py
```

**PowerShell (Windows)**

```powershell
python .\session3_lab1_ocr.py
python .\session3_lab2_hand_pinch.py
```

**Command Prompt / CMD (Windows)**

```cmd
python session3_lab1_ocr.py
python session3_lab2_hand_pinch.py
```

---

### Session 4: Final Project & Showcase (เลือก 1 จาก 3 โปรเจกต์)

#### การติดตั้งไลบรารีเฉพาะโปรเจกต์และการรัน

1. **Project A: Hand Skeleton & Gesture Control**
    - **Bash:** `pip install mediapipe pyautogui && python project_a_gesture_control/main.py`
    - **PowerShell:** `pip install mediapipe pyautogui; python .\project_a_gesture_control\main.py`
    - **CMD:** `pip install mediapipe pyautogui && python project_a_gesture_control\main.py`

2. **Project B: Face Recognition & Attendance**
    - เตรียมโฟลเดอร์ `known_faces/` พร้อมภาพใบหน้าต้นแบบอย่างน้อย 3 คน
    - **ทางเลือก A (`face_recognition` dlib):**
        - **Bash:** `pip install cmake dlib face-recognition && python project_b_face_attendance/main_dlib.py`
        - **PowerShell:** `pip install cmake dlib face-recognition; python .\project_b_face_attendance\main_dlib.py`
        - **CMD:** `pip install cmake dlib face-recognition && python project_b_face_attendance\main_dlib.py`
    - **ทางเลือก B (`OpenCV LBPH` — แนะนำหากติดตั้ง dlib ไม่ผ่าน):**
        - **Bash:** `pip uninstall -y opencv-python && pip install opencv-contrib-python && python project_b_face_attendance/main_lbph.py`
        - **PowerShell:** `pip uninstall -y opencv-python; pip install opencv-contrib-python; python .\project_b_face_attendance\main_lbph.py`
        - **CMD:** `pip uninstall -y opencv-python && pip install opencv-contrib-python && python project_b_face_attendance\main_lbph.py`

3. **Project C: License Plate OCR (ALPR)**
    - เตรียมภาพรถยนต์ที่ `data/car.jpg`
    - **Bash:** `pip install pytesseract imutils && python project_c_license_plate_ocr/main.py`
    - **PowerShell:** `pip install pytesseract imutils; python .\project_c_license_plate_ocr\main.py`
    - **CMD:** `pip install pytesseract imutils && python project_c_license_plate_ocr\main.py`

#### การบันทึกไฟล์ `requirements.txt` ก่อนส่งงาน (ห้ามส่งโฟลเดอร์ `venv/`)

- **Bash:** `pip freeze > requirements.txt`
- **PowerShell:** `pip freeze | Out-File -Encoding utf8 requirements.txt`
- **CMD:** `pip freeze > requirements.txt`

---

## English Lab Manual

### Overview & Offline Web Application Usage

Open `index.html` directly in any modern browser (Chrome, Edge, Safari, Firefox) to access all 4 interactive workshop sessions offline. Use the top-right **Language Toggle (`ไทย / English`)** on any page to switch the entire interface and simulators between Thai and English.

### Required Downloads, Why LTS, Environment PATH, Global vs Local Environments & VSCode Extensions

#### 1. Software Downloads (Where to Go & What to Choose)

| Software               | Official Download                               | Recommended Version / Installer                                                                                                                                     | Role in Workshop                                                     |
| :--------------------- | :---------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :------------------------------------------------------------------- |
| **Python**             | `https://www.python.org/downloads/`             | **Python 3.11 or 3.12 (Stable)** — On Windows, check **Add python.exe to PATH**                                                                                     | Core language for OpenCV, MediaPipe, NumPy, and all lab scripts      |
| **VSCode**             | `https://code.visualstudio.com/`                | Windows: User Installer (x64) with **Add to PATH** / macOS: Universal / Linux: `.deb`                                                                               | Primary editor for Python, HTML/CSS/JS, and Integrated Terminal      |
| **Git / Git Bash**     | `https://git-scm.com/downloads`                 | Standalone Installer (64-bit) — Bundles **Git Bash** on Windows                                                                                                     | Git version control (`commit`/`push`) and Unix-like shell on Windows |
| **Tesseract-OCR**      | `https://github.com/UB-Mannheim/tesseract/wiki` | Windows: 64-bit installer (check `Thai` language data) / macOS: `brew install tesseract tesseract-lang` / Linux: `sudo apt install tesseract-ocr tesseract-ocr-tha` | Required for Session 3 (OCR) and Project C (License Plate ALPR)      |
| **Node.js (Optional)** | `https://nodejs.org/`                           | Always choose **LTS (Long-Term Support)** over Current                                                                                                              | JavaScript syntax checking and extending Web App / dev tooling       |

#### 2. Why Choose LTS or a Stable Release?

- **LTS (Long-Term Support)** releases receive long-term stability and security fixes without sudden breaking API changes.
- For Python Computer Vision, choose a mature stable release (**Python 3.11–3.12**) instead of a brand-new bleeding-edge version because libraries such as `opencv-python`, `mediapipe`, and `dlib` publish pre-built binary wheels for stable versions first, preventing C++ build errors.

#### 3. Do You Need Environment PATH, and Why?

- **Yes** — check `Add to PATH` when installing Python/VSCode, and add `C:\Program Files\Tesseract-OCR` to Windows System PATH.
- **Why**: `PATH` is the list of directories your OS searches whenever you run short commands (`python`, `pip`, `git`, `code`, `tesseract`). Without it, the terminal reports `'python' is not recognized` or `command not found`.

#### 4. Global Environment vs Local Environment (`venv`) Across Different OS & AI Tools

- **Global Environment**: Your system-wide Python installation. Installing every project's libraries globally causes dependency conflicts when two projects require incompatible versions.
- **Local Environment (`venv`)**: An isolated per-project environment with its own Python and packages that can be deleted without affecting your system.
- **Best Practices Across Mixed OSes & AI Coding Assistants (ChatGPT, Gemini, Claude, Copilot)**:
    1. Create a fresh `venv` per project and **never push `venv/` to Git** (keep it in `.gitignore`) because its binaries are OS-specific.
    2. Share dependencies via `requirements.txt` (`pip freeze > requirements.txt` / `pip install -r requirements.txt`).
    3. Before running any `pip install` or terminal command suggested by an AI assistant, verify `(venv)` is active in your prompt and ensure the command matches your OS shell.

#### 5. Recommended VSCode Extensions for This Project

- **Python & Computer Vision**:
    - **Python** (`ms-python.python`) — Run, debug, and select your `venv` interpreter automatically
    - **Pylance** (`ms-python.vscode-pylance`) — Fast IntelliSense and type checking for OpenCV/NumPy
    - **Ruff** (`charliermarsh.ruff`) — Ultra-fast Python Linter & PEP 8 Formatter
    - **Python Indent** (`KevinRose.vsc-python-indent`) — Automatic block indentation
- **HTML / CSS / JS (Companion Web App)**:
    - **Live Server** (`ritwickdey.LiveServer`) — Localhost preview with automatic live reload
    - **Auto Rename Tag** (`formulahendry.auto-rename-tag`) — Syncs opening and closing HTML tag names automatically
    - **Path Intellisense** (`christian-kohler.path-intellisense`) — Autocompletes file and directory paths
    - **HTMLHint** (`HTMLHint.vscode-htmlhint`) — HTML markup linter
    - **Prettier - Code formatter** (`esbenp.prettier-vscode`) — Consistent formatting for HTML, CSS, JS, and Markdown
- **Productivity, Git & Documentation**:
    - **Error Lens** (`usernamehw.errorlens`) — Inline diagnostics at the end of each line
    - **GitLens** (`eamodio.gitlens`) — Commit history, diffs, and Git management in VSCode
    - **Markdown Preview Enhanced** (`shd101wyy.markdown-preview-enhanced`) — Rich live preview for `README.md`

---

### Terminal Execution Guide (Read Before Starting)

#### 1. Should You Run Line-by-Line or Copy-Paste the Whole Block?

**Answer: Always copy and execute one command at a time (Line-by-Line). Do NOT paste an entire multi-line block at once**, for four critical reasons:

1. **Prevents Accidental Global Installs**: If `venv` creation or activation fails, pasting an entire block causes `pip install` to keep executing and install packages into your global Python environment instead of `venv`.
2. **Shell Context Switch on `activate`**: In Windows CMD (`activate.bat`) and certain PowerShell sessions, activating a virtual environment resets or alters the shell execution context, which can drop or misorder trailing pasted commands.
3. **Incompatible Comment Syntax**: Lines starting with `#` fail in Windows CMD (which uses `REM`), while `REM` fails in Bash, Zsh, and Git Bash.
4. **Step-by-Step Verification**: Running line by line lets you confirm `(venv)` appears at the start of your prompt before running `pip install`.

#### 2. Shell, Path Separator (`/` vs `\`), and `venv` Folder Reference

| Shell / Environment            | Path Separator | Python Command | Activate `venv` Command        | Important Notes                                                                                                                                                              |
| :----------------------------- | :------------: | :------------- | :----------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Bash / Zsh** (macOS / Linux) |      `/`       | `python3`      | `source venv/bin/activate`     | Modern macOS defaults to Zsh; commands match Bash identically                                                                                                                |
| **Git Bash** (Windows)         |      `/`       | `python`       | `source venv/Scripts/activate` | Uses Unix forward slash `/`, but Windows creates `Scripts/` instead of `bin/`                                                                                                |
| **PowerShell** (Windows)       |      `\`       | `python`       | `.\venv\Scripts\Activate.ps1`  | If blocked, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` first                                                                                                  |
| **CMD** (Windows)              |      `\`       | `python`       | `venv\Scripts\activate.bat`    | Does not support `#` comments; always run one line at a time                                                                                                                 |
| **WSL2** (Ubuntu on Windows)   |      `/`       | `python3`      | `source venv/bin/activate`     | Uses native Linux paths, but direct webcam and `cv2.imshow()` access requires extra `usbipd-win`/WSLg setup; use native Windows Git Bash, PowerShell, or CMD for webcam labs |

---

### Session 1: Environment Setup & OpenCV Basics

#### Step 1: Create and Activate Virtual Environment (`venv`)

**Bash / Zsh (macOS / Linux / WSL2)**

```bash
cd starter_code
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Git Bash (Windows)**

```bash
cd starter_code
python -m venv venv
source venv/Scripts/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**PowerShell (Windows)**

```powershell
cd starter_code
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> PowerShell Note: If script execution is restricted, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` first.

**Command Prompt / CMD (Windows)**

```cmd
cd starter_code
python -m venv venv
venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
```

#### Step 2: Verify Installation & Run Session 1 Labs

**Bash / Zsh (macOS / Linux / WSL2)**

```bash
python -c "import cv2, numpy; print('OpenCV:', cv2.__version__, 'NumPy:', numpy.__version__)"
python session1_lab1_image.py
python session1_lab2_webcam.py
```

**PowerShell (Windows)**

```powershell
python -c "import cv2, numpy; print('OpenCV:', cv2.__version__, 'NumPy:', numpy.__version__)"
python .\session1_lab1_image.py
python .\session1_lab2_webcam.py
```

**Command Prompt / CMD (Windows)**

```cmd
python -c "import cv2, numpy; print('OpenCV:', cv2.__version__, 'NumPy:', numpy.__version__)"
python session1_lab1_image.py
python session1_lab2_webcam.py
```

---

### Session 2: Image Processing & Object Detection

Ensure `(venv)` is active in your terminal, then run each lab script (press `q` to close webcam windows):

**Bash / Zsh (macOS / Linux / WSL2)**

```bash
python session2_lab1_contours.py
python session2_lab2_motion.py
python session2_lab3_face.py
```

**PowerShell (Windows)**

```powershell
python .\session2_lab1_contours.py
python .\session2_lab2_motion.py
python .\session2_lab3_face.py
```

**Command Prompt / CMD (Windows)**

```cmd
python session2_lab1_contours.py
python session2_lab2_motion.py
python session2_lab3_face.py
```

---

### Session 3: Advanced Vision & Automation

#### Step 1: Install Tesseract-OCR Binary & Python Packages

**Bash / Zsh (macOS / Linux / WSL2)**

```bash
# macOS:
brew install tesseract
# Ubuntu / Debian:
sudo apt-get update && sudo apt-get install -y tesseract-ocr

pip install pytesseract imutils mediapipe pyautogui
```

**PowerShell (Windows)**

```powershell
# Install Tesseract-OCR from https://github.com/UB-Mannheim/tesseract/wiki
pip install pytesseract imutils mediapipe pyautogui
```

**Command Prompt / CMD (Windows)**

```cmd
REM Install Tesseract-OCR from https://github.com/UB-Mannheim/tesseract/wiki
pip install pytesseract imutils mediapipe pyautogui
```

#### Step 2: Run Session 3 Labs

**Bash / Zsh (macOS / Linux / WSL2)**

```bash
python session3_lab1_ocr.py
python session3_lab2_hand_pinch.py
```

**PowerShell (Windows)**

```powershell
python .\session3_lab1_ocr.py
python .\session3_lab2_hand_pinch.py
```

**Command Prompt / CMD (Windows)**

```cmd
python session3_lab1_ocr.py
python session3_lab2_hand_pinch.py
```

---

### Session 4: Final Project & Showcase

#### Running Each Capstone Track

- **Project A (Hand Skeleton Gesture Control)**
    - **Bash:** `python project_a_gesture_control/main.py`
    - **PowerShell:** `python .\project_a_gesture_control\main.py`
    - **CMD:** `python project_a_gesture_control\main.py`
- **Project B (Face Recognition Attendance — Option A: dlib)**
    - **Bash:** `python project_b_face_attendance/main_dlib.py`
    - **PowerShell:** `python .\project_b_face_attendance\main_dlib.py`
    - **CMD:** `python project_b_face_attendance\main_dlib.py`
- **Project B (Face Recognition Attendance — Option B: OpenCV LBPH)**
    - **Bash:** `python project_b_face_attendance/main_lbph.py`
    - **PowerShell:** `python .\project_b_face_attendance\main_lbph.py`
    - **CMD:** `python project_b_face_attendance\main_lbph.py`
- **Project C (License Plate OCR / ALPR)**
    - **Bash:** `python project_c_license_plate_ocr/main.py`
    - **PowerShell:** `python .\project_c_license_plate_ocr\main.py`
    - **CMD:** `python project_c_license_plate_ocr\main.py`

#### Final Submission Packaging Checklist

1. Include all `.py` source files (`main.py`, `utils.py`) — **exclude `venv/`**.
2. Export dependencies: `pip freeze > requirements.txt`.
3. Include your project `README.md` (Features, Installation, Run Steps, Challenges & Fixes).
4. Include generated output files (`output/attendance.csv`, `output/plates.csv`, or screenshots).
5. Record a 1-2 minute demo screen capture and submit as `FirstName-LastName_ProjectX.zip`.
