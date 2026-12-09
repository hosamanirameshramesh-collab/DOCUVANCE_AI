"""
DOCUVANCE AI Configuration Module.
Handles paths for both web mode and packaged Windows desktop (.exe) mode,
Tesseract OCR discovery, upload security limits, document schemas, and Privacy Shield patterns.
"""
import os
import re
import shutil
import sys
from pathlib import Path


def get_bundle_dir() -> Path:
    """Return the directory containing templates/static/assets (works in PyInstaller too)."""
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent


def get_data_dir() -> Path:
    """
    Return a writable directory for SQLite DB, uploads, and reports.
    In desktop/frozen mode (or when DOCUVANCE_DATA_DIR is set), uses %LOCALAPPDATA%\\DOCUVANCE_AI.
    In standard web development mode, uses the project directory.
    """
    override = os.environ.get("DOCUVANCE_DATA_DIR")
    if override:
        data_dir = Path(override)
    elif getattr(sys, "frozen", False) or os.environ.get("DOCUVANCE_DESKTOP_MODE") == "1":
        local_app_data = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
        data_dir = Path(local_app_data) / "DOCUVANCE_AI"
    else:
        data_dir = Path(__file__).resolve().parent

    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir


BUNDLE_DIR = get_bundle_dir()
DATA_DIR = get_data_dir()


class Config:
    APP_NAME = "DOCUVANCE AI"
    APP_SUBTITLE = "Universal Document Intelligence and Structured Reporting Platform"
    APP_TAGLINE = "From Document Reading to Intelligent Business Decisions."
    VERSION = "1.0.0"

    SECRET_KEY = os.environ.get("DOCUVANCE_SECRET_KEY", os.urandom(32).hex())
    HOST = os.environ.get("DOCUVANCE_HOST", "0.0.0.0" if os.environ.get("PORT") else "127.0.0.1")
    PORT = int(os.environ.get("PORT") or os.environ.get("DOCUVANCE_PORT", "5000"))

    BUNDLE_DIR = BUNDLE_DIR
    DATA_DIR = DATA_DIR
    UPLOAD_FOLDER = str(DATA_DIR / "uploads")
    REPORTS_FOLDER = str(DATA_DIR / "reports")
    DATABASE_PATH = str(DATA_DIR / "database" / "docuvance.db")
    TEMPLATE_FOLDER = str(BUNDLE_DIR / "templates")
    STATIC_FOLDER = str(BUNDLE_DIR / "static")

    # Upload security
    MAX_CONTENT_LENGTH = 25 * 1024 * 1024  # 25 MB per request
    MAX_SINGLE_FILE_BYTES = 20 * 1024 * 1024  # 20 MB per file
    ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "jpeg"}

    # Optional external LLM key (strictly optional, never required for core features)
    OPTIONAL_LLM_ENABLED = bool(os.environ.get("OPENAI_API_KEY") or os.environ.get("GEMINI_API_KEY"))

    # Supported document classes
    DOCUMENT_CATEGORIES = [
        "Invoice",
        "Application",
        "Official Letter",
        "Purchase Order",
        "Receipt",
        "Certificate",
        "Unknown Document",
    ]

    # Extraction field schemas per category
    CATEGORY_SCHEMAS = {
        "Invoice": [
            "supplier_name",
            "invoice_number",
            "invoice_date",
            "due_date",
            "subtotal",
            "tax",
            "total_amount",
            "items",
        ],
        "Application": [
            "applicant_name",
            "application_id",
            "contact_details",
            "qualifications",
            "application_date",
            "additional_fields",
        ],
        "Official Letter": [
            "reference_number",
            "issuing_authority",
            "date",
            "subject",
            "recipient",
            "main_content",
        ],
        "Purchase Order": [
            "po_number",
            "supplier",
            "order_date",
            "item_descriptions",
            "quantities",
            "unit_prices",
            "total_amount",
        ],
        "Receipt": [
            "merchant",
            "receipt_number",
            "date",
            "amount",
            "payment_reference",
        ],
        "Certificate": [
            "holder_name",
            "certificate_number",
            "issuing_authority",
            "issue_date",
            "validity_information",
        ],
        "Unknown Document": [
            "document_title",
            "reference_id",
            "detected_date",
            "detected_amount",
            "key_entities",
        ],
    }

    # Tesseract OCR candidate paths on Windows
    TESSERACT_CANDIDATES = [
        os.environ.get("TESSERACT_CMD", ""),
        shutil.which("tesseract") or "",
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
        str(Path.home() / "AppData" / "Local" / "Programs" / "Tesseract-OCR" / "tesseract.exe"),
    ]

    SUPPORTED_OCR_LANGUAGES = {
        "eng": "English",
        "kan": "Kannada",
        "hin": "Hindi",
    }

    # Privacy Shield detection patterns
    PRIVACY_PATTERNS = {
        "email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
        "phone": re.compile(r"(?:\+?\d{1,3}[\s-]?)?(?:\(?\d{3,5}\)?[\s-]?)?\d{3,5}[\s-]?\d{4}\b"),
        "aadhaar_like": re.compile(r"\b\d{4}[\s-]\d{4}[\s-]\d{4}\b"),
        "pan_like": re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"),
        "ssn_like": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
        "card_or_account": re.compile(r"\b(?:\d[ -]*?){13,16}\b"),
    }


def ensure_runtime_directories(cfg=Config):
    """Create required writable directories safely."""
    for folder in [
        cfg.UPLOAD_FOLDER,
        cfg.REPORTS_FOLDER,
        str(Path(cfg.DATABASE_PATH).parent),
    ]:
        os.makedirs(folder, exist_ok=True)


def detect_tesseract():
    """
    Locate Tesseract binary and available language packs without pretending it exists.
    Returns dict with availability, path, version, and installed languages.
    """
    tesseract_path = None
    for candidate in Config.TESSERACT_CANDIDATES:
        if candidate and os.path.isfile(candidate):
            tesseract_path = candidate
            break

    if not tesseract_path:
        return {
            "installed": False,
            "path": None,
            "version": None,
            "languages": [],
            "supported_packs": {k: False for k in Config.SUPPORTED_OCR_LANGUAGES},
            "message": "Tesseract OCR executable was not found on this Windows system.",
        }

    try:
        import pytesseract

        pytesseract.pytesseract.tesseract_cmd = tesseract_path
        version = str(pytesseract.get_tesseract_version())
        langs = pytesseract.get_languages(config="")
    except Exception as exc:
        return {
            "installed": False,
            "path": tesseract_path,
            "version": None,
            "languages": [],
            "supported_packs": {k: False for k in Config.SUPPORTED_OCR_LANGUAGES},
            "message": f"Tesseract found at {tesseract_path} but failed to initialize: {exc}",
        }

    supported_packs = {
        code: (code in langs) for code in Config.SUPPORTED_OCR_LANGUAGES
    }
    return {
        "installed": True,
        "path": tesseract_path,
        "version": version,
        "languages": sorted(langs),
        "supported_packs": supported_packs,
        "message": f"Tesseract OCR {version} is active.",
    }
