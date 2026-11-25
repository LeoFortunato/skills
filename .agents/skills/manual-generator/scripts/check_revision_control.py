"""Inspect final DOCX revision control without editing the document."""

import argparse
from datetime import datetime
from pathlib import Path
import re
import sys
import unicodedata
from zipfile import BadZipFile, ZipFile
import xml.etree.ElementTree as ET


NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
LABELS = (
    "Revisão N°", "Data", "Descrição da Revisão", "Elaborador",
    "Data de Aprovação", "Aprovador",
)
INCOMPLETE = {
    "n/a", "na", "pendente", "a definir", "a confirmar", "nao informado",
    "aguardando aprovacao", "pendente de aprovacao", "nao aprovado",
}


def normalize(value):
    value = unicodedata.normalize("NFKD", value.casefold())
    return " ".join("".join(c for c in value if not unicodedata.combining(c)).split())


def text(element):
    return " ".join(
        "".join(run.text or "" for run in paragraph.findall(".//w:t", NS)).strip()
        for paragraph in element.findall(".//w:p", NS)
    ).strip()


def rows(table):
    return [
        [text(cell) for cell in row.findall("w:tc", NS)]
        for row in table.findall("w:tr", NS)
    ]


def revision_tables(root):
    def label_key(value):
        return normalize(value.replace("º", "°"))

    expected = [label_key(label) for label in LABELS]
    found = []
    for table in root.findall(".//w:tbl", NS):
        values = rows(table)
        if values and [label_key(v) for v in values[0]] == expected:
            found.append((table, values))
    return found


def incomplete(value):
    normalized = normalize(value).strip("[]{} ")
    return (
        not normalized
        or normalized in INCOMPLETE
        or all(c in "-–—_. " for c in normalized)
        or "{{" in value or "[A DEFINIR]" in value.upper()
    )


def date_value(value):
    if not re.fullmatch(r"\d{2}/\d{2}/\d{4}", value):
        raise ValueError(value)
    return datetime.strptime(value, "%d/%m/%Y").date()


def inspect(path):
    errors = []
    with ZipFile(path) as package:
        if package.testzip() is not None:
            raise BadZipFile("Entrada corrompida no DOCX.")
        parts = {
            name: ET.fromstring(package.read(name))
            for name in package.namelist()
            if name == "word/document.xml"
            or re.fullmatch(r"word/(?:header|footer)\d+\.xml", name)
        }
    body = parts["word/document.xml"]
    tables = revision_tables(body)
    if len(tables) != 1:
        errors.append("O corpo deve conter exatamente um quadro de versionamento com os seis campos do modelo.")
    for name, root in parts.items():
        if name != "word/document.xml" and revision_tables(root):
            errors.append(f"Quadro de versionamento em cabeçalho/rodapé: {name}.")
    if len(tables) != 1:
        return errors
    table, values = tables[0]
    if table.findall(".//w:instrText", NS) or table.findall(".//w:fldSimple", NS):
        errors.append("O quadro deve ser preenchido diretamente, sem campos vinculados.")
    history = values[1:]
    if not history:
        errors.append("O quadro não contém nenhuma revisão preenchida.")
        return errors
    previous_number = -1
    previous_date = None
    for index, row in enumerate(history, 1):
        prefix = f"Revisão na linha {index}"
        if len(row) != 6:
            errors.append(f"{prefix}: são necessárias seis células sem mesclagem.")
            continue
        for label, value in zip(LABELS, row):
            if incomplete(value):
                errors.append(f"{prefix}: campo '{label}' vazio ou pendente.")
        if not re.fullmatch(r"\d+", row[0]):
            errors.append(f"{prefix}: número de revisão inválido.")
        else:
            number = int(row[0])
            if number <= previous_number:
                errors.append(f"{prefix}: números devem ser únicos e crescentes.")
            previous_number = number
        dates = {}
        for column in (1, 4):
            try:
                dates[column] = date_value(row[column])
            except ValueError:
                errors.append(f"{prefix}: '{LABELS[column]}' deve ser uma data válida em DD/MM/AAAA.")
        if 1 in dates:
            if previous_date is not None and dates[1] < previous_date:
                errors.append(f"{prefix}: a data é anterior à revisão precedente.")
            previous_date = dates[1]
    latest = history[-1]
    if len(latest) != 6:
        return errors
    # Check only headers referenced by sections; ignore unused package parts.
    relationship_root = None
    with ZipFile(path) as package:
        if "word/_rels/document.xml.rels" in package.namelist():
            relationship_root = ET.fromstring(package.read("word/_rels/document.xml.rels"))
    targets = {}
    if relationship_root is not None:
        targets = {
            rel.get("Id"): rel.get("Target", "")
            for rel in relationship_root
        }
    used_headers = set()
    relationship_ns = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
    for reference in body.findall(".//w:headerReference", NS):
        target = targets.get(reference.get(relationship_ns + "id"), "")
        name = target.lstrip("/") if target.startswith("/") else "word/" + target
        used_headers.add(name)
    if not used_headers:
        errors.append("Não foi encontrado cabeçalho de identificação referenciado pelo documento.")
    for name in sorted(used_headers):
        if name not in parts:
            errors.append(f"Cabeçalho referenciado não encontrado: {name}.")
            continue
        header = normalize(text(parts[name]))
        matches = {
            "emissão": re.findall(r"data\s+(?:de\s+)?emissao\s*:\s*(\d{2}/\d{2}/\d{4})", header),
            "revisão": re.findall(r"data\s+(?:de\s+)?revisao\s*:\s*(\d{2}/\d{2}/\d{4})", header),
            "número": re.findall(r"(?<!data )(?<!de )\brevisao\s*:\s*(\d+)\b", header),
        }
        for label, found in matches.items():
            if len(found) != 1:
                errors.append(f"{name}: informe um único valor válido para {label} no cabeçalho.")
        if len(matches["revisão"]) == 1 and matches["revisão"][0] != latest[1]:
            errors.append(f"{name}: data de revisão diverge da última linha do quadro.")
        if len(matches["número"]) == 1 and matches["número"][0] != latest[0]:
            errors.append(f"{name}: número da revisão diverge da última linha do quadro.")
        if len(matches["emissão"]) == 1:
            try:
                issue = date_value(matches["emissão"][0])
                if issue > date_value(latest[1]):
                    errors.append(f"{name}: emissão posterior à revisão atual.")
            except ValueError:
                errors.append(f"{name}: confira as datas de emissão e revisão.")
    return errors


def main():
    parser = argparse.ArgumentParser(description="Confere o quadro de versionamento e o cabeçalho de um manual DOCX final.")
    parser.add_argument("document", type=Path, help="Caminho do manual DOCX.")
    args = parser.parse_args()
    try:
        errors = inspect(args.document)
    except (OSError, BadZipFile, ET.ParseError, KeyError) as exc:
        print(f"Não foi possível inspecionar o DOCX: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("Versionamento incompleto ou inconsistente:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Conferência estrutural aprovada. Confirme as fontes, a aprovação real e a revisão visual antes de entregar.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
