#!/usr/bin/env python3
"""Lightweight domain-based documentation audit (read-only by default) — agnostic to company/LLM/harness."""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
if not (ROOT / "AGENTS.md").exists():
    ROOT = pathlib.Path.cwd()

IGNORE_DIRS = {
    ".git",
    ".venv",
    "venv",
    ".build-venv",
    "__pycache__",
    ".agents",
    ".impeccable",
    "node_modules",
    ".mypy_cache",
    ".pytest_cache",
}
ALLOWED_DOMAINS = {
    "mapping",
    "integracao",
    "controles-financeiros",
    "reconciliacao",
    "traceabilidade",
    "dashboards",
    "governanca",
    "marketplace",
}
SOLUTION_ROOTS = (
    "ferramentas-web",
    "automacoes",
    "analises-e-planilhas",
    "integracoes",
)
SECRET_PATTERNS = (
    (r"sk-[A-Za-z0-9]{20,}", "possivel chave API"),
    (r"fc-[A-Za-z0-9]{20,}", "possivel Firecrawl API key"),
    (r"gh[pousr]_[A-Za-z0-9]{30,}", "possivel GitHub token"),
    (r"AKIA[0-9A-Z]{16}", "possivel AWS key"),
    (r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----", "chave privada"),
    (r"(?i)(api_key|apikey|secret|password)\s*=\s*['\"][^'\"]{8,}['\"]", "credencial hard-coded"),
)


def is_ignored_part(part: str) -> bool:
    return part in IGNORE_DIRS or part.startswith(".venv") or part.startswith(".build-venv")


def is_workflow_dir(p: pathlib.Path) -> bool:
    if not p.is_dir():
        return False
    if is_ignored_part(p.name) or p.name.startswith("."):
        return False
    return (p / "README.md").exists()


def extract_domain(readme_text: str):
    """Extract domain slug supporting both Dominio and Domínio."""
    m = re.search(r"^\s*Dom[ií]nio:\s*([a-z\-]+)", readme_text, re.MULTILINE | re.IGNORECASE)
    if m:
        return m.group(1).strip().lower()
    return None


def read_unreleased(changelog: pathlib.Path):
    """Read only the [Unreleased] section, never historical release sections."""
    if not changelog.exists():
        return None
    section = []
    found = False
    with changelog.open(encoding="utf-8", errors="ignore") as source:
        for line in source:
            stripped = line.strip()
            if not found:
                if re.match(r"^##\s+\[Unreleased\]", stripped, re.IGNORECASE):
                    found = True
                    section.append(line)
                elif re.match(r"^##\s+\[", stripped):
                    break
                continue
            if re.match(r"^##\s+\[", stripped):
                break
            section.append(line)
    return "".join(section) if found else None


def scan():
    """Scan repository workflows and transversal documentation against governance rules."""
    issues = []
    workflows = []

    for name in SOLUTION_ROOTS:
        root_dir = ROOT / name
        if not root_dir.is_dir():
            continue
        for d in sorted(root_dir.iterdir()):
            if not d.is_dir() or is_ignored_part(d.name) or d.name.startswith("."):
                continue
            readme = d / "README.md"
            rel_readme = f"{d.relative_to(ROOT).as_posix()}/README.md"
            if readme.exists():
                workflows.append(d)
                try:
                    txt = readme.read_text(encoding="utf-8", errors="ignore")
                    if not txt.strip():
                        issues.append(("Falta", rel_readme, "README.md vazio"))
                    else:
                        dom = extract_domain(txt)
                        if dom and dom not in ALLOWED_DOMAINS:
                            issues.append(("Atencao", rel_readme, f"dominio '{dom}' invalido"))
                except OSError:
                    issues.append(("Atencao", rel_readme, "nao foi possivel ler README.md"))
            else:
                issues.append(("Falta", rel_readme, "pasta de projeto sem README.md"))

    if is_workflow_dir(ROOT / "manuais"):
        workflows.append(ROOT / "manuais")
        try:
            txt = (ROOT / "manuais" / "README.md").read_text(encoding="utf-8", errors="ignore")
            dom = extract_domain(txt)
            if dom and dom not in ALLOWED_DOMAINS:
                issues.append(("Atencao", "manuais/README.md", f"dominio '{dom}' invalido"))
        except OSError:
            pass

    # Validate the central index against the solution folders and relative links.
    index_path = ROOT / "conhecimento" / "index.md"
    if not index_path.exists():
        issues.append(("Falta", "conhecimento/index.md", "criar indice central de projetos"))
    else:
        index_text = index_path.read_text(encoding="utf-8", errors="ignore")
        for w in workflows:
            entry = f"../{w.relative_to(ROOT).as_posix()}/README.md"
            if entry not in index_text:
                issues.append(("Atencao", "conhecimento/index.md", f"projeto '{w.relative_to(ROOT).as_posix()}' nao listado no indice"))
        for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", index_text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            local_target = target.split("#", 1)[0]
            if not local_target:
                continue
            if not (index_path.parent / local_target).resolve().exists():
                issues.append(("Atencao", "conhecimento/index.md", f"link quebrado: '{target}'"))

    # CHANGELOG validation
    changelog = ROOT / "CHANGELOG.md"
    unreleased = read_unreleased(changelog)
    if changelog.exists():
        if unreleased is None:
            issues.append(("Atencao", "CHANGELOG.md", "secao [Unreleased] ausente"))
    else:
        issues.append(("Falta", "CHANGELOG.md", "criar CHANGELOG (Keep a Changelog)"))

    # Secrets audit (alert only)
    for p in ROOT.rglob("*.md"):
        if any(is_ignored_part(part) for part in p.parts):
            continue
        try:
            if p.resolve() == changelog.resolve():
                t = unreleased or ""
            else:
                t = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pat, label in SECRET_PATTERNS:
            if re.search(pat, t):
                if "env.example" in str(p):
                    continue
                issues.append((
                    "Atencao",
                    p.relative_to(ROOT).as_posix(),
                    f"alerta de segredo: {label} — remover o valor e documentar configuracao segura sem repetir o segredo",
                ))
                break

    # Check common/
    common = ROOT / "common"
    if common.exists() and not (common / "README.md").exists():
        issues.append(("Atencao", "common/README.md", "common/ sem README — documentar reuso ou remover"))

    # Root knowledge base (transversal) — Both: profiles + consolidated view + glossary
    kb_base = ROOT / "conhecimento" / "knowledge-base"
    kb_readme = kb_base / "README.md"
    kb_matriz = kb_base / "matriz-sistemas.md"
    kb_gloss = kb_base / "glossario.md"
    kb_empresas = kb_base / "empresas"
    if kb_base.exists():
        if not kb_readme.exists():
            issues.append(("Falta", "conhecimento/knowledge-base/README.md", "criar indice da base de conhecimento"))
        if not kb_empresas.exists() or not any(kb_empresas.glob("*.md")):
            issues.append(("Falta", "conhecimento/knowledge-base/empresas/", "criar ficha de empresa"))
        if not kb_matriz.exists():
            issues.append(("Falta", "conhecimento/knowledge-base/matriz-sistemas.md", "criar matriz consolidada"))
        if not kb_gloss.exists():
            issues.append(("Atencao", "conhecimento/knowledge-base/glossario.md", "criar glossario"))

    # Opportunities — simple backlog
    opp_backlog = ROOT / "conhecimento" / "oportunidades" / "backlog.md"
    if opp_backlog.exists():
        try:
            btxt = opp_backlog.read_text(encoding="utf-8", errors="ignore")
            for col in ["ID", "Titulo", "Dominio", "Impacto", "Status"]:
                if col not in btxt:
                    issues.append(("Atencao", "conhecimento/oportunidades/backlog.md", f"coluna '{col}' ausente — usar oportunidades-backlog.md"))
                    break
            ids = re.findall(r"OPP-\d{3}", btxt)
            if len(ids) != len(set(ids)):
                issues.append(("Atencao", "conhecimento/oportunidades/backlog.md", "IDs OPP duplicados — usar sequencial unico"))
        except OSError:
            pass

    return issues, workflows


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="Audita a documentação; por padrão, não altera arquivos.")
    parser.add_argument("--output", type=pathlib.Path, help="salva o relatório neste caminho; não sobrescreve arquivo existente")
    parser.add_argument("--strict", action="store_true", help="retorna exit code 1 se houver pendencias 'Falta'")
    args = parser.parse_args()

    issues, workflows = scan()
    out = [f"# Auditoria docs — {ROOT.name}", ""]
    det = ", ".join(sorted(w.relative_to(ROOT).as_posix() for w in workflows)) if workflows else "nenhum"
    out.append(f"Workflows detectados: {det}")
    out.append("Organização: por tipo de entrega")
    out.append("")
    if not issues:
        out.append("OK — nenhuma pendencia detectada.")
    else:
        out.append("| Status | Arquivo | Acao |")
        out.append("|---|---|---|")
        for status, arquivo, acao in issues:
            out.append(f"| {status} | {arquivo} | {acao} |")
    report = "\n".join(out)
    print(report)
    if args.output:
        report_path = args.output if args.output.is_absolute() else ROOT / args.output
        try:
            with report_path.open("x", encoding="utf-8") as destination:
                destination.write(report + "\n")
        except FileExistsError:
            print(f"Erro: '{report_path}' já existe; relatório não sobrescrito.", file=sys.stderr)
            return 1
        except OSError as error:
            print(f"Erro ao salvar relatório em '{report_path}': {error}", file=sys.stderr)
            return 1
        print(f"\nRelatório salvo em {report_path}.", file=sys.stderr)

    if args.strict and any(status == "Falta" for status, _, _ in issues):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
