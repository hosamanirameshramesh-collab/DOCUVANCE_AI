# DOCUVANCE AI

**Universal Document Intelligence and Structured Reporting Platform**  
*"From Document Reading to Intelligent Business Decisions."*

---

## 1. Project Overview

DOCUVANCE AI is a privacy-first, locally runnable document intelligence platform built for Windows 11. It ingests PDFs, scanned PDFs, and images, extracts page-wise text and structured schemas using a coordinated five-agent deterministic pipeline, traces every extracted value back to its exact source page and text quote (**ProofTrace**), reconciles related documents (**MultiDoc Detective**), checks application completeness, compares document versions, protects sensitive PII (**Privacy Shield**), and generates downloadable PDF, Excel, and JSON reports.

No paid AI API is required for any core feature.

---

## 2. Key Features

- **Five Coordinated AI Agents**: Reader Agent, Classification Agent, Extraction Agent, Validation & Intelligence Agent, and Reporting Agent.
- **ProofTrace**: Click any extracted field to jump to the cited page and highlight supporting text directly on the document preview.
- **MultiDoc Detective**: Group related Purchase Orders, Invoices, and Receipts (e.g., PO Rs. 50,000 vs. Invoice Rs. 55,000) to detect price variances, missing documents, and supplier mismatches with a visual relationship map.
- **Document Intelligence Chat**: Retrieval-grounded Q&A citing exact filenames and page numbers; clearly states *"Information not found in the uploaded documents."* when absent.
- **Application Completeness Checker**: Configurable checklists for required fields and attachments with exportable PDF review reports.
- **Document Version Comparison**: Side-by-side line diff, changed dates, changed amounts, and downloadable change reports.
- **Privacy Shield**: PII pattern detection, optional export masking, path-traversal protection, and full audit history.
- **Intelligent Workflow Assistant & Approval Center**: Suggests post-analysis tasks requiring explicit human approval.
- **Analytics & AI Performance Lab**: Live Chart.js telemetry from SQLite plus a real synthetic benchmark runner measuring classification accuracy, field extraction accuracy, OCR success rate, and processing speed.

---

## 3. Technology Stack

- **Backend**: Python 3.12, Flask, SQLite
- **Document Reading & OCR**: PyMuPDF (`fitz`), `pytesseract`, Pillow
- **Reporting & Data**: ReportLab (PDF), Pandas & OpenPyXL (Excel), JSON
- **Frontend**: HTML5, CSS3 (Dark-Navy Glassmorphism), JavaScript, Chart.js
- **Testing**: Pytest
- **Desktop Packaging**: PyWebView + PyInstaller

---

## 4. Project Folder Structure

```text
DOCUVANCE_AI/
├── app.py                     # Flask application factory & localhost server
├── config.py                  # Paths, Tesseract detection, schemas, security limits
├── requirements.txt           # Python dependencies
├── start_docuvance.bat        # One-click Windows web launcher
├── README.md                  # Beginner guide
├── agents/                    # 5-Agent pipeline + central orchestrator
│   ├── orchestrator.py
│   ├── reader_agent.py
│   ├── classification_agent.py
│   ├── extraction_agent.py
│   ├── validation_agent.py
│   └── reporting_agent.py
├── services/                  # Business logic modules
│   ├── upload_service.py
│   ├── multidoc_service.py
│   ├── chat_service.py
│   ├── application_checker_service.py
│   ├── version_compare_service.py
│   ├── privacy_service.py
│   ├── report_service.py
│   ├── demo_service.py
│   └── lab_service.py
├── routes/                    # Flask blueprints
│   ├── main_routes.py
│   ├── document_routes.py
│   ├── intelligence_routes.py
│   └── analytics_routes.py
├── database/                  # SQLite schema & connection manager
│   ├── schema.sql
│   └── db.py
├── templates/                 # 14+ responsive Jinja2 HTML templates
├── static/                    # CSS & JS assets
├── uploads/                   # Securely stored uploaded documents
├── reports/                   # Generated PDF/XLSX/JSON exports
├── tests/                     # Pytest automated test suite
└── desktop/                   # PyWebView desktop app & PyInstaller builder
    ├── desktop_app.py
    ├── create_icon.py
    └── build_windows.bat
```

---

## 5. Windows 11 Installation Instructions

1. Open **Command Prompt** or **PowerShell** inside the `DOCUVANCE_AI` folder.
2. Follow the Python, Virtual Environment, and Tesseract OCR steps below—or simply double-click `start_docuvance.bat` to automate Steps 6, 7, and 9!

---

## 6. Python Setup

1. Download Python 3.11 or 3.12 (64-bit) from https://www.python.org/downloads/
2. During setup, **check "Add Python to PATH"**.
3. Verify in PowerShell:
   ```powershell
   python --version
   ```

---

## 7. Virtual Environment Setup

```powershell
cd "DOCUVANCE_AI"
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks script activation, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 8. Tesseract OCR Installation (For Scanned PDFs & Images)

Digital PDFs work immediately with PyMuPDF. To enable OCR for scanned PDFs and JPG/PNG images (English, Kannada, and Hindi):

1. Download the **Tesseract OCR Windows installer** (UB Mannheim build) from:
   https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer and install to the default path:
   `C:\Program Files\Tesseract-OCR\`
3. During installation, expand **Additional language data (download)** and select:
   - **Kannada (`kan`)**
   - **Hindi (`hin`)**
   *(English `eng` is included by default.)*
4. Restart DOCUVANCE AI and open **Settings** in the sidebar to confirm Tesseract and all language packs show **Ready**.

---

## 9. How to Run the Website

**Option A — One-Click Launcher (Recommended):**
Double-click `start_docuvance.bat`. It checks Python, creates `venv` if missing, installs dependencies, initializes SQLite, starts the server on `http://127.0.0.1:5000`, and opens your browser.

**Option B — Manual Command:**
```powershell
.\venv\Scripts\python.exe app.py
```
Then open `http://127.0.0.1:5000` in your browser.

For a quick hackathon demo, click **Load Hackathon Demo** in the top bar to generate 6 realistic PDFs and populate the MultiDoc Detective PO (Rs. 50,000) vs. Invoice (Rs. 55,000) discrepancy case.

---

## 10. How to Stop the Server

Click inside the Command Prompt window running DOCUVANCE AI and press **`Ctrl + C`**, or close the terminal window.

---

## 11. How to Generate the Windows Desktop Application (.exe)

After testing the web application:
1. Run `desktop\build_windows.bat` (or from PowerShell inside `DOCUVANCE_AI`):
   ```powershell
   .\desktop\build_windows.bat
   ```
2. PyInstaller packages the app into:
   `dist\DOCUVANCE_AI.exe`
3. Double-click `dist\DOCUVANCE_AI.exe` to launch DOCUVANCE AI in a standalone desktop window (no browser tab needed). User uploads, reports, and the SQLite database are stored safely in `%LOCALAPPDATA%\DOCUVANCE_AI`.

---

## 12. Troubleshooting Common Errors

- **"Tesseract OCR is not installed"**: Install Tesseract into `C:\Program Files\Tesseract-OCR\tesseract.exe` as described in Section 8.
- **"Requested OCR language pack not installed"**: Re-run the Tesseract installer and check `kan` / `hin` under Additional language data, or switch the OCR language in **Settings** to `eng`.
- **Port 5000 already in use**: Set `$env:DOCUVANCE_PORT = "5055"` before running `python app.py`.
- **Running Automated Tests**:
  ```powershell
  .\venv\Scripts\python.exe -m pytest -v
  ```
