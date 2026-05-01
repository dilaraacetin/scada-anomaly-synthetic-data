#!/usr/bin/env python3
"""
Kurulum Doğrulama Script'i
==========================

Tüm gerekli paketlerin kurulu ve çalışıyor olduğunu doğrular.
Pazartesi günü venv kurulumundan sonra çalıştır.

Kullanım:
    python verify_setup.py
"""

import importlib
import sys

# Renk kodları (terminal output için)
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"


def check_python_version():
    """Python 3.10+ olduğunu kontrol et."""
    version = sys.version_info
    if version.major == 3 and version.minor >= 10:
        print(f"{GREEN}✅ Python {version.major}.{version.minor}.{version.micro}{RESET}")
        return True
    else:
        print(
            f"{RED}❌ Python 3.10+ gerekli, mevcut: "
            f"{version.major}.{version.minor}.{version.micro}{RESET}"
        )
        return False


def check_package(package_name, import_name=None, min_version=None):
    """Bir paketin kurulu ve doğru versiyonda olduğunu kontrol et."""
    import_name = import_name or package_name
    try:
        module = importlib.import_module(import_name)
        version = getattr(module, "__version__", "unknown")

        if min_version and version != "unknown":
            from packaging import version as pkg_version

            try:
                if pkg_version.parse(version) < pkg_version.parse(min_version):
                    print(
                        f"{YELLOW}⚠️  {package_name} versiyon {version}, "
                        f"min {min_version} bekleniyor{RESET}"
                    )
                    return False
            except Exception:
                pass

        print(f"{GREEN}✅ {package_name:25s} {version}{RESET}")
        return True
    except ImportError as e:
        print(f"{RED}❌ {package_name:25s} kurulu değil ({e}){RESET}")
        return False


def main():
    print(f"\n{BLUE}{'=' * 60}")
    print("  Synthetic Log Generator - Kurulum Doğrulama")
    print(f"{'=' * 60}{RESET}\n")

    print(f"{BLUE}📌 Python Versiyonu{RESET}")
    py_ok = check_python_version()
    print()

    # Kontrol edilecek paketler: (paket_adı, import_adı, min_versiyon)
    packages = [
        # Network & Protocols
        ("scapy", "scapy", "2.5.0"),
        ("pymodbus", "pymodbus", "3.0.0"),
        ("pysnmp", "pysnmp", "4.4.0"),
        # Data & Stats
        ("numpy", "numpy", "1.24.0"),
        ("scipy", "scipy", "1.10.0"),
        ("scikit-learn", "sklearn", "1.3.0"),
        ("pandas", "pandas", "2.0.0"),
        ("pyarrow", "pyarrow", "14.0.0"),
        # Visualization
        ("matplotlib", "matplotlib", "3.7.0"),
        ("seaborn", "seaborn", "0.12.0"),
        # Config & Validation
        ("pyyaml", "yaml", "6.0"),
        ("pydantic", "pydantic", "2.0.0"),
        ("jinja2", "jinja2", "3.1.0"),
        # Graph
        ("networkx", "networkx", "3.0"),
        # Log Parsing
        ("drain3", "drain3", "0.9.0"),
        # Synthetic helpers
        ("faker", "faker", "20.0.0"),
        # Notebooks
        ("jupyter", "jupyter", None),
        ("ipykernel", "ipykernel", None),
        # Dev tools
        ("pre-commit", "pre_commit", "3.5.0"),
        ("black", "black", "23.0.0"),
        ("ruff", "ruff", None),
        ("pytest", "pytest", "7.4.0"),
    ]

    print(f"{BLUE}📦 Paketler{RESET}")
    results = []
    for pkg_info in packages:
        results.append(check_package(*pkg_info))

    print()

    # Özet
    total = len(results) + 1
    passed = sum(results) + (1 if py_ok else 0)
    failed = total - passed

    print(f"{BLUE}{'=' * 60}")
    print("  ÖZET")
    print(f"{'=' * 60}{RESET}")
    print(f"Toplam: {total}, {GREEN}Başarılı: {passed}{RESET}, ", end="")
    if failed > 0:
        print(f"{RED}Başarısız: {failed}{RESET}")
        print(f"\n{YELLOW}💡 Eksik paketleri kurmak için:{RESET}")
        print("   pip install -r requirements.txt")
        return 1
    else:
        print(f"{GREEN}Başarısız: 0{RESET}")
        print(f"\n{GREEN}🎉 Tüm paketler hazır! Kodlamaya başlayabilirsin.{RESET}\n")
        return 0


if __name__ == "__main__":
    sys.exit(main())
