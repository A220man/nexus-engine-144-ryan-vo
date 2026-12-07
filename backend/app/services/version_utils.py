import re
from typing import List, Optional, Tuple
from packaging import version as pkg_version


def normalize_version(version: str) -> str:
    """Normalize version string by removing 'v' prefix and ensuring proper format."""
    v = version.strip()
    if v.startswith('v'):
        v = v[1:]
    return v


def parse_version(version: str) -> Tuple[int, ...]:
    """Parse version string into tuple of integers for comparison."""
    normalized = normalize_version(version)
    # Handle semver with possible pre-release/build metadata
    match = re.match(r'^(\d+)\.(\d+)\.(\d+)', normalized)
    if match:
        return tuple(map(int, match.groups()))
    return (0, 0, 0)


def compare_versions(v1: str, v2: str) -> int:
    """Compare two version strings. Returns -1 if v1 < v2, 0 if equal, 1 if v1 > v2."""
    try:
        return -1 if pkg_version.parse(normalize_version(v1)) < pkg_version.parse(normalize_version(v2)) else (1 if pkg_version.parse(normalize_version(v1)) > pkg_version.parse(normalize_version(v2)) else 0)
    except Exception:
        # Fallback to tuple comparison
        t1 = parse_version(v1)
        t2 = parse_version(v2)
        if t1 < t2:
            return -1
        elif t1 > t2:
            return 1
        return 0


def version_satisfies(version: str, requirement: str) -> bool:
    """Check if a version satisfies a requirement (basic semver support)."""
    try:
        from packaging.specifiers import SpecifierSet
        spec = SpecifierSet(requirement)
        return pkg_version.parse(normalize_version(version)) in spec
    except Exception:
        # Simple fallback for basic comparisons
        if requirement.startswith('>='):
            return compare_versions(version, requirement[2:]) >= 0
        elif requirement.startswith('<='):
            return compare_versions(version, requirement[2:]) <= 0
        elif requirement.startswith('>'):
            return compare_versions(version, requirement[1:]) > 0
        elif requirement.startswith('<'):
            return compare_versions(version, requirement[1:]) < 0
        elif requirement.startswith('~'):
            # Compatible release: ~2.10.0 means >=2.10.0 <2.11.0
            # Strip the ~ and parse the reference version
            ref = requirement[1:]  # Remove leading ~
            ref_parts = normalize_version(ref).split('.')
            if len(ref_parts) >= 2:
                # Parse major.minor reference
                try:
                    ref_major = int(ref_parts[0])
                    ref_minor = int(ref_parts[1])
                    # Parse version to check
                    ver_parts = normalize_version(version).split('.')
                    ver_major = int(ver_parts[0]) if len(ver_parts) > 0 else 0
                    ver_minor = int(ver_parts[1]) if len(ver_parts) > 1 else 0
                    # Check: same major.minor, any patch
                    return ver_major == ref_major and ver_minor == ref_minor
                except (ValueError, IndexError):
                    pass
            return False
        elif requirement.startswith('='):
            return version == requirement[1:]
        elif requirement.startswith('^'):
            # Caret: ^2.10.0 means >=2.10.0 <3.0.0 (for non-pre-release)
            # Strip the ^ and get the reference
            ref = requirement[1:]  # Remove leading ^
            ref_parts = normalize_version(ref).split('.')
            if len(ref_parts) >= 3:
                try:
                    ref_major = int(ref_parts[0])
                    ref_minor = int(ref_parts[1])
                    ref_patch = int(ref_parts[2])
                    # Parse version to check
                    ver_parts = normalize_version(version).split('.')
                    ver_major = int(ver_parts[0]) if len(ver_parts) > 0 else 0
                    ver_minor = int(ver_parts[1]) if len(ver_parts) > 1 else 0
                    ver_patch = int(ver_parts[2]) if len(ver_parts) > 2 else 0

                    # Caret: ^X.Y.Z means >=X.Y.Z <X+1.0.0
                    # Check 1: major must match
                    if ver_major != ref_major:
                        return False

                    # Check 2: version must be >= X.Y.Z
                    # i.e., minor > Y OR (minor == Y AND patch >= Z)
                    # For major version 0: ^0.Y.Z means >=0.Y.Z <0.(Y+1).0
                    # i.e., major==0 AND minor==Y exactly
                    if ver_major == 0:
                        return ver_minor == ref_minor
                    else:
                        # For major version > 0: minor > Y OR (minor == Y AND patch >= Z)
                        return ver_minor > ref_minor or (ver_minor == ref_minor and ver_patch >= ref_patch)
                except (ValueError, IndexError):
                    pass
            # Fallback for short references like ^2 or ^2.1
            if len(ref_parts) >= 1:
                try:
                    ref_major = int(ref_parts[0])
                    ver_parts = normalize_version(version).split('.')
                    ver_major = int(ver_parts[0]) if len(ver_parts) > 0 else 0
                    return ver_major == ref_major
                except (ValueError, IndexError):
                    pass
            return version == requirement
        return version == requirement


def get_lts_name(version: str) -> Optional[str]:
    """Get LTS codename for a Node.js version."""
    normalized = normalize_version(version)
    major = normalized.split('.')[0]
    
    lts_map = {
        '4': 'argon',
        '6': 'boron',
        '8': 'carbon',
        '10': 'dubnium',
        '12': 'erbium',
        '14': 'fermium',
        '16': 'gallium',
        '18': 'hydrogen',
        '20': 'iron',
        '22': 'jod',
    }
    return lts_map.get(major)


def sort_versions(versions: List[str], reverse: bool = False) -> List[str]:
    """Sort version strings naturally."""
    return sorted(versions, key=lambda v: parse_version(v), reverse=reverse)


def is_lts_version(version: str) -> bool:
    """Check if a version is an LTS release."""
    return get_lts_name(version) is not None


def extract_version_from_string(text: str) -> Optional[str]:
    """Extract version pattern from text (e.g., 'v20.10.0' from 'Now using node v20.10.0')."""
    match = re.search(r'v?(\d+\.\d+\.\d+)', text)
    if match:
        return f"v{match.group(1)}"
    return None