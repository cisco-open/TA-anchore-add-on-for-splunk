# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

<!-- textlint-disable -->

## [Unreleased]

### TBA

## [1.1.0] - 2026-05-20

### Changed
- Migrated UI to Splunk UCC framework
- Replaced Add-on Builder generated JavaScript with UCC-generated build
- Python library directory renamed from `aob_py3` to `aob_py39` for version-specific support

### Fixed
- Removed vulnerable axios (v1.7.2) and moment.js libraries from JS bundle
- Removed deprecated Mako template (security risk for arbitrary code execution)
- Removed unused `lib2to3` package causing Splunk app validation failures
- Removed `PySocks-1.7.1.dist-info` containing flagged public IP addresses
- Added `interval` and `start_by_shell` to `inputs.conf.spec` to resolve undefined setting warnings

### Added
- `python.required = 3.9` to inputs.conf and restmap.conf
- `[id]` stanza in app.conf for AppInspect compliance
- Support for future Python 3.13 via version-specific library directories

## [1.0.0] - 2025-12-20

### Added
- Initial release
- Anchore vulnerability data collection via API
- Dynamic index selection dashboard
- Multi-account and multi-registry support
- Real-time alerting system
- HEC integration for reliable data ingestion

<!-- textlint-enable -->
