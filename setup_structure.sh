#!/bin/bash
# Klasör yapısını oluşturan script
# Repo root'unda çalıştır

set -e

echo "📁 Klasör yapısı oluşturuluyor..."

# Ana klasörler
mkdir -p config
mkdir -p scenarios
mkdir -p src/protocols
mkdir -p data/real_samples
mkdir -p data/profiles
mkdir -p data/generated/pcaps
mkdir -p data/generated/syslog
mkdir -p data/generated/labels
mkdir -p data/generated/metadata
mkdir -p data/generated/validation
mkdir -p notebooks
mkdir -p docs/sync_notes
mkdir -p tests/test_protocols
mkdir -p tests/test_scenarios
mkdir -p tests/test_integration
mkdir -p .github/workflows

# __init__.py dosyaları (Python paket olması için)
touch src/__init__.py
touch src/protocols/__init__.py
touch tests/__init__.py
touch tests/test_protocols/__init__.py
touch tests/test_scenarios/__init__.py
touch tests/test_integration/__init__.py

# .gitkeep dosyaları (boş klasörler git'e push edilsin diye)
touch data/real_samples/.gitkeep
touch data/profiles/.gitkeep
touch data/generated/pcaps/.gitkeep
touch data/generated/syslog/.gitkeep
touch data/generated/labels/.gitkeep
touch data/generated/metadata/.gitkeep
touch data/generated/validation/.gitkeep
touch docs/sync_notes/.gitkeep
touch scenarios/.gitkeep

echo "✅ Klasör yapısı tamamlandı"
echo ""
echo "📋 Yapı:"
find . -type d -not -path '*/\.*' | sort
