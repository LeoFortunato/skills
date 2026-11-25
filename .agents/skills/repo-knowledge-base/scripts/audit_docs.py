#!/usr/bin/env python3
"""Lightweight domain-based documentation audit (alert only) — agnostic to company/LLM/harness."""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
if not (ROOT / "AGENTS.md").exists():
    ROOT = pathlib.Path.cwd()

IGNORE_DIRS = {".git", ".venv", "venv", "__pycache__", ".agents", "node_modules", ".mypy_cache", ".pytest_cache"}
ALLOWED_DOMAINS = {"mapping", "integracao", "controles-financeiros", "reconciliacao", "traceabilidade", "dashboards", "governanca", "marketplace"}


def is_workflow_dir(p: pathlib.Path) -> bool:
    if not p.is_dir():
        return False
    if p.name in IGNORE_DIRS or p.name.startswith("."):
        return False
    return (p / "README.md").exists()


def extract_domain(readme_text: str):
    """Extract domain slug supporting both Dominio and Domínio."""
    m = re.search(r"^\s*Dom[ií]nio:\s*([a-z\-]+)", readme_text, re.MULTILINE | re.IGNORECASE)
    if m:
        return m.group(1).strip().lower()
    return None


def read_unreleased(changelog: pathlib.Path):
    """Read only the Unreleased section, never historical release sections."""
    if not changelog.exists():
        return None
    section = []
    found = False
    with changelog.open(encoding="utf-8", errors="ignore") as source:
        for line in source:
            if not found:
                if re.match(r"^##\s+\[Unreleased\]", line.strip(), re.IGNORECASE):
                    found = True
                    section.append(line)
                elif re.match(r"^##\s+\[", line.strip()):
                    break
                continue
            if re.match(r"^##\s+\[", line.strip()):
                break
            section.append(line)
    return "".join(section) if found else None


def scan():
    """Scan repository workflows and transversal documentation against governance rules."""
    issues = []
    solution_roots = ("ferramentas-web", "automacoes", "analises-e-planilhas", "integracoes")
    workflows = [d for name in solution_roots if (ROOT / name).is_dir()
                 for d in (ROOT / name).iterdir() if is_workflow_dir(d)]
    if is_workflow_dir(ROOT / "manuais"):
        workflows.append(ROOT / "manuais")
    for w in workflows:
        try:
            txt = (w / "README.md").read_text(encoding="utf-8", errors="ignore")
            dom = extract_domain(txt)
            if dom and dom not in ALLOWED_DOMAINS:
                issues.append(("Atencao", f"{w.relative_to(ROOT)}/README.md", f"dominio '{dom}' invalido"))
        except Exception:
            pass

    # Validate the central index against the solution folders.
    index_path = ROOT / "conhecimento" / "index.md"
    if not index_path.exists():
        issues.append(("Falta", "conhecimento/index.md", "criar indice central de projetos"))
    else:
        text = index_path.read_text(encoding="utf-8", errors="ignore")
        for w in workflows:
            entry = f"../{w.relative_to(ROOT).as_posix()}/README.md"
            if entry not in text:
                issues.append(("Atencao", "conhecimento/index.md", f"projeto '{w.name}' nao listado no indice"))

    # CHANGELOG validation
    changelog = ROOT / "CHANGELOG.md"
    unreleased = read_unreleased(changelog)
    if changelog.exists():
        if unreleased is None:
            issues.append(("Atencao", "CHANGELOG.md", "secao [Unreleased] ausente"))
    else:
        issues.append(("Falta", "CHANGELOG.md", "criar CHANGELOG (Keep a Changelog)"))

    # Secrets audit (alert only)
    secret_patterns = [
        (r"sk-[A-Za-z0-9]{20,}", "possivel chave API"),
        (r"AKIA[0-9A-Z]{16}", "possivel AWS key"),
        (r"-----BEGIN (RSA )?PRIVATE KEY-----", "chave privada"),
        (r"(?i)(api_key|apikey|secret|password)\s*=\s*['\"][^'\"]{8,}['\"]", "credencial hard-coded"),
    ]
    for p in ROOT.rglob("*.md"):
        if any(part in IGNORE_DIRS for part in p.parts):
            continue
        try:
            if p.resolve() == changelog.resolve():
                t = unreleased or ""
            else:
                t = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for pat, label in secret_patterns:
            if re.search(pat, t):
                if "env.example" in str(p):
                    continue
                issues.append(("Atencao", f"{p.relative_to(ROOT)}", f"alerta de segredo: {label} — remover o valor e documentar configuracao segura sem repetir o segredo"))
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
        except Exception:
            pass

    return issues, workflows


def main():
    parser = argparse.ArgumentParser(description="Audita a documentação; por padrão, não altera arquivos.")
    parser.add_argument("--output", type=pathlib.Path, help="salva o relatório neste caminho; não sobrescreve arquivo existente")
    args = parser.parse_args()

    issues, workflows = scan()
    out = []
    out.append(f"# Auditoria docs — {ROOT.name}")
    out.append("")
    if workflows:
        det = ", ".join(str(w.relative_to(ROOT)).replace("\\", "/") for w in sorted(workflows, key=lambda x: str(x)))
    else:
        det = "nenhum"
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
    return 0


if __name__ == "__main__":
    sys.exit(main())
