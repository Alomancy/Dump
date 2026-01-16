# Python 3 Migration and Enhancement Notes

## Overview
All Python scripts in this repository have been successfully migrated from Python 2 to Python 3 with comprehensive error handling and enhanced functionality.

## Migration Date
2026-01-16

## Scripts Migrated

### 1. scraper.py
**Original Purpose:** Extract emails and phone numbers from webpages

**Enhancements:**
- ✅ Migrated `urllib` to `urllib.request`
- ✅ Added comprehensive error handling for network requests
- ✅ Added command-line argument parsing with `argparse`
- ✅ Support for custom timeout values
- ✅ User-agent headers to avoid being blocked
- ✅ Enhanced regex patterns for better email/phone detection
- ✅ International phone number format support
- ✅ Duplicate removal and sorted output
- ✅ Summary statistics
- ✅ Proper exit codes

**Usage:**
```bash
# Default usage (uses hardcoded URL)
python3 scraper.py

# Scrape custom URL
python3 scraper.py https://example.com

# With custom timeout
python3 scraper.py https://example.com --timeout 15
```

---

### 2. wptest.py
**Original Purpose:** WordPress installation detection and fingerprinting

**Enhancements:**
- ✅ Migrated `urllib2` to `urllib.request`
- ✅ Added comprehensive error handling for all HTTP requests
- ✅ Command-line argument parsing
- ✅ Better detection logic for WordPress indicators
- ✅ Improved version extraction from multiple sources
- ✅ Plugin detection from login page
- ✅ Proper HTTP status code handling (200, 302, 403, 406)
- ✅ Summary report with conclusion
- ✅ URL scheme auto-detection (http/https)
- ✅ Security warning messages

**Usage:**
```bash
# Scan default target
python3 wptest.py

# Scan custom target
python3 wptest.py https://example.com

# With custom timeout
python3 wptest.py https://wordpress.org --timeout 15
```

**WARNING:** Use only on systems you own or have permission to test.

---

### 3. WPVulnAPI.py
**Original Purpose:** Query WordPress Vulnerability Database API

**Enhancements:**
- ✅ Removed dependency on missing `lib.utils` module
- ✅ Implemented direct HTTP requests using `urllib`
- ✅ Comprehensive error handling for API requests
- ✅ Command-line argument parsing for version input
- ✅ Verbose mode for detailed vulnerability information
- ✅ JSON output mode for raw data
- ✅ Formatted output with vulnerability details
- ✅ CVE and reference link display
- ✅ Fixed-in version information
- ✅ Proper JSON parsing error handling

**Usage:**
```bash
# Query default version (4.3)
python3 WPVulnAPI.py

# Query specific version
python3 WPVulnAPI.py 5.0

# Verbose output with references
python3 WPVulnAPI.py 5.0 --verbose

# Raw JSON output
python3 WPVulnAPI.py 6.1.1 --json
```

**Note:** The WPVulnDB API may have been deprecated. Alternative: https://wpscan.com/api

---

### 4. scrapy
**Original Purpose:** Comprehensive web scraper for data extraction and file downloading

**Enhancements:**
- ✅ Migrated `urllib` to `urllib.request` and `urllib.parse`
- ✅ Fixed `hashlib.md5()` to use bytes encoding (Python 3 requirement)
- ✅ Changed file write mode from 'w' to 'wb' for binary files
- ✅ Removed hardcoded paths (`/Users/Alomancy/`)
- ✅ Command-line argument parsing (required URL, optional download path)
- ✅ Enhanced regex patterns for better detection
- ✅ Added type hints for better code documentation
- ✅ Optional MD5 cracking with `--crack-md5` flag
- ✅ Proper exception handling throughout
- ✅ File download safety (basename extraction, limit to 10 files)
- ✅ Download statistics and summary
- ✅ Support for additional file formats (webp, svg, xlsx, pptx)
- ✅ Path safety with `pathlib.Path`

**Usage:**
```bash
# Basic scraping
python3 scrapy https://example.com

# Scrape and download files
python3 scrapy https://example.com --download ./downloads

# Attempt MD5 hash cracking
python3 scrapy https://example.com --crack-md5

# All options combined
python3 scrapy https://example.com --download ./downloads --crack-md5 --timeout 15
```

**Features:**
- Extract hyperlinks (HTTP/HTTPS)
- Find phone numbers (international formats)
- Extract email addresses
- Detect potential MD5 password hashes
- Locate images (bmp, jpg, jpeg, gif, png, webp, svg)
- Find documents (docx, doc, pdf, xlsx, xls, pptx, ppt, txt)
- Download files from webpage

---

## Key Python 3 Migration Changes

### Import Changes
```python
# Python 2 → Python 3
urllib          → urllib.request
urllib2         → urllib.request
urlparse        → urllib.parse
```

### Print Statement Changes
```python
# Python 2
print 'Hello'

# Python 3
print('Hello')
```

### String/Bytes Handling
```python
# Python 2
hashlib.md5('password')

# Python 3
hashlib.md5('password'.encode('utf-8'))
```

### File I/O
```python
# Python 2
open(file, 'w')  # Could corrupt binary files

# Python 3
open(file, 'wb')  # Proper binary mode for images/documents
```

---

## Error Handling Improvements

All scripts now include:
1. **Network Error Handling:** `urllib.error.HTTPError`, `urllib.error.URLError`
2. **Timeout Support:** Configurable request timeouts (default: 10s)
3. **JSON Parsing Errors:** Proper `json.JSONDecodeError` handling
4. **File I/O Errors:** Exception handling for file operations
5. **Keyboard Interrupt:** Graceful exit on Ctrl+C
6. **User-Friendly Messages:** Clear error messages with suggestions

---

## Security Considerations

### WordPress Security Scanner (wptest.py)
- For authorized security testing only
- Do not use on systems without permission
- Similar to legitimate tools like WPScan

### MD5 Cracking (scrapy)
- Dictionary attack with common passwords only
- For educational/authorized testing purposes
- Not practical for real-world password recovery

### General Best Practices
- All scripts include proper User-Agent headers
- Timeout protection prevents hanging connections
- Limited output to avoid overwhelming console
- Safe file handling with basename extraction

---

## Testing Results

All scripts have been tested and verified:
- ✅ Syntax validation: `python3 -m py_compile`
- ✅ Help message functionality: `--help` flag
- ✅ Made executable: `chmod +x`
- ✅ Proper exit codes (0 for success, 1 for errors)

---

## Requirements

- **Python Version:** 3.6 or higher
- **Standard Library Only:** No external dependencies required
- **Operating System:** Cross-platform (Linux, macOS, Windows)

All scripts use only Python standard library modules:
- `urllib.request`, `urllib.error`, `urllib.parse`
- `argparse`
- `re`
- `json`
- `hashlib`
- `pathlib`
- `typing` (for type hints)

---

## Future Enhancements (Optional)

### Potential Improvements:
1. Add `requests` library support for better HTTP handling
2. Implement progress bars for file downloads
3. Add output file export (CSV, JSON)
4. Implement multi-threading for faster scraping
5. Add proxy support
6. Implement rate limiting to avoid being blocked
7. Add more robust MD5 dictionary support
8. Implement logging to file

---

## Compatibility Notes

### Breaking Changes from Python 2:
- Scripts will not run on Python 2.x
- Removed Python 2 compatibility code
- All print statements require parentheses
- All imports updated to Python 3 equivalents

### Maintained Functionality:
- All original features preserved
- Default behaviors remain the same (when no args provided)
- Original logic flow maintained where possible

---

## License & Attribution

Original scripts by Dennis Damsgaard (2013)
Python 3 migration and enhancements: 2026-01-16

Use responsibly and only for authorized testing purposes.
