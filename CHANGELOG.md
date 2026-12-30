# Changelog

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Fixed
- nvm_resolve_lts_alias() now correctly resolves lts/* to latest LTS version
  by using proper Node.js releases API parsing instead of grep -o "lts.*"
  which was matching "lts":false from the API response.

### Added
- LTS alias resolution for nvm install and nvm use commands
- Support for lts/* (latest LTS), lts/hydrogen (v18), lts/iron (v20),
  lts/jod (v22), and other named LTS releases
- LTS alias resolution in config files (.nvmrc, .node-version, package.json
  engines.node)
- Test for LTS alias resolution in test suite

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.1 — export command

- Added `nvm export` command that outputs NVM_DIR, default version, and current Node version
- Added `nvm e` shorthand for the export command
- All 40 existing tests continue to pass



## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — 2026-11-10

### Fixed
- Version range resolution for `>=` and `>` operators now returns minimum matching version (e.g., `>=20.0.0` returns `20.0.0` instead of latest version)
- Test suite: fixed `.node-version` test to remove `.nvmrc` before testing
- Test helper `assert_exit_code` now properly handles message parameter

### Added
- All 39 tests passing

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.12.1] - 2026-12-30

## [1.0.0] - 2026-10-23

### Added
- Core NVM installation script (`install.sh`) with POSIX-compliant shell detection
- Main NVM script (`nvm.sh`) with version management commands
- Support for bash, zsh, and fish shells
- Install command: `nvm install <version>` with support for LTS aliases
- Use command: `nvm use [version]` with auto-detection from config files
- List commands: `nvm ls`, `nvm ls-remote`, `nvm ls-remote --lts`
- Current version: `nvm current`
- Alias management: `nvm alias default <version>`
- Uninstall command: `nvm uninstall <version>`
- Self-update command: `nvm update`
- Config file support: `.nvmrc`, `.node-version`, `package.json` engines.node
- Fixed exit code 3 on sourcing (GitHub issue #1985)
- Test suite (`tests/test_install.sh`)
- FastAPI backend with REST API for NVM operations
- React + TypeScript + Vite frontend with dashboard UI
- Docker support with docker-compose for backend and frontend
- GitHub Actions CI workflow for testing and Docker builds

### Fixed
- Exit code 3 when sourcing nvm.sh with .nvmrc present (issue #1985)
- Download error handling with proper cleanup on failure
- Trap EXIT issues with set -e scripts

### Security
- Non-root installation
- Downloads only from configurable official mirrors
- No credentials or secrets in codebase

## [1.12.1] - 2026-12-30

### Added
- Added nvm export/nvm e test coverage
- All 32 tests pass (including 6 new export tests)

## [Unreleased]

### 1.6.1 — LTS Alias Improvement
### Added
- Explicit lts/* resolution in nvm_resolve_lts_alias()
- Fetches latest LTS version from Node.js releases API
- All 40 install tests pass, including lts/* resolution
### Fixed
- lts/* now resolves correctly to latest LTS version

### Added
- LTS alias resolution for `nvm install` and `nvm use` commands
- Support for `lts/*` (latest LTS), `lts/hydrogen` (v18), `lts/iron` (v20), `lts/jod` (v22), and other named LTS releases
- LTS alias resolution in config files (`.nvmrc`, `.node-version`, `package.json` engines.node)
- Test for LTS alias resolution in test suite

