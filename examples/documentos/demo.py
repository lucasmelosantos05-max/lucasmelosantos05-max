"""Demonstração independente com dados fictícios; não lê ou altera PDFs."""
from datetime import date
from decimal import Decimal
import re
import unicodedata


def slug(value):
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode().upper()
    return re.sub(r"[^A-Z0-9]+", "_", ascii_text).strip("_")


def nome_comprovante(data, fornecedor, valor):
    return f"COMPROVANTE_{date.fromisoformat(data).isoformat()}_{slug(fornecedor)}_{Decimal(valor):.2f}.pdf"


def nome_holerite(competencia, colaborador):
    periodo = date.fromisoformat(competencia + "-01").strftime("%Y-%m")
    return f"HOLERITE_{periodo}_{slug(colaborador)}.pdf"


if __name__ == "__main__":
    exemplos = [
        ("arquivo_001.pdf", nome_comprovante("2026-11-01", "Fornecedor Exemplo", "150.00")),
        ("arquivo_002.pdf", nome_holerite("2026-11", "Colaborador Exemplo")),
    ]
    for original, sugestao in exemplos:
        print(f"{original} -> {sugestao}")
