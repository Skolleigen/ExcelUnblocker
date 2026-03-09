# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-03-09

### Added
- Initial release of Excel Unblocker
- CLI command `excel-unblocker` for removing sheet-level protection
- Python API for programmatic use via `unblock_excel()` function
- Support for Excel 2007+ `.xlsx` files
- Preservation of all formulas, data, and formatting
- Detailed output reporting with UTC timestamp
- Multi-sheet processing support
- Comprehensive documentation and usage examples

### Security
- Tool is designed for authorized internal use only
- Does not bypass file-level encryption
- Does not recover passwords
