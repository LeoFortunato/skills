#!/usr/bin/env python3
"""Scaffold workflow in Layout B. Agnostic to company/LLM/harness; domain-specific."""
import argparse
import pathlib
import datetime
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
if not (ROOT / "AGENTS.md").exists():
    ROOT = pathlib.Path.cwd()

TEMPLATES = pathlib.Path(__file__).parent.parent / "assets" / "templates"

ALLOWED_DOMAINS = ["mapping", "integracao", "controles-financeiros", "reconciliacao", "traceabilidade", "dashboards", "governanca", "marketplace"]


def load_template(name: str) -> str:
    p = TEMPLATES / name
    if p.exists():
        return p.read_text(encoding="utf-8")
    return ""


def render(text: str, workflow: str, dominio: str) -> str:
    date = datetime.date.today().isoformat()
    return (text.replace("{{workflow-name}}", workflow)
                .replace("{{workflow}}", workflow)
                .replace("{{dominio}}", dominio)
                .replace("{{date}}", date)
                .replace("{{repo-name}}", ROOT.name)
                .replace("{{layout}}", "B"))


def scaffold(workflow: str, dominio: str, solution_type: str, force: bool = False):
    if not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", workflow):
        print(f"Erro: nome '{workflow}' deve ser hyphen-case (ex: reconciliacao-pagamentos).", file=sys.stderr)
        sys.exit(2)
    if dominio not in ALLOWED_DOMAINS:
        print(f"Erro: dominio '{dominio}' invalido. Use um de: {', '.join(ALLOWED_DOMAINS)}", file=sys.stderr)
        sys.exit(2)
    target = ROOT / solution_type / workflow
    if target.exists() and not force:
        print(f"Erro: '{target}' já existe. Use --force para sobrescrever.", file=sys.stderr)
        sys.exit(1)

    (target / "docs").mkdir(parents=True, exist_ok=True)
    (target / "scripts").mkdir(parents=True, exist_ok=True)

    readme_tpl = load_template("workflow-readme.md") or "# {{workflow-name}}\nDominio: {{dominio}}\n"
    overview_tpl = load_template("overview.md") or "# Overview — {{workflow-name}}\nDominio: {{dominio}}\n"
    reconciliation_tpl = load_template("reconciliation.md")

    (target / "README.md").write_text(render(readme_tpl, workflow, dominio), encoding="utf-8")
    (target / "docs" / "overview.md").write_text(render(overview_tpl, workflow, dominio), encoding="utf-8")

    # reconciliation.md mandatory for reconciliacao/controles-financeiros
    if dominio in ("reconciliacao", "controles-financeiros"):
        if reconciliation_tpl:
            (target / "docs" / "reconciliation.md").write_text(render(reconciliation_tpl, workflow, dominio), encoding="utf-8")
        else:
            (target / "docs" / "reconciliation.md").write_text(f"# Reconciliacao — {workflow}\nDominio: {dominio}\n\n[Regras auditaveis + validacao esperado vs. realizado]\n", encoding="utf-8")

    runbook = target / "docs" / "runbook.md"
    if not runbook.exists():
        runbook.write_text(f"# Runbook — {workflow}\nDominio: {dominio}\n\n[Passos operacionais quando houver execucao manual]\n", encoding="utf-8")

    # Add the new project to the central solution index.
    index_path = ROOT / "conhecimento" / "index.md"
    if not index_path.exists():
        raise RuntimeError("conhecimento/index.md is missing")
    else:
        text = index_path.read_text(encoding="utf-8")
        link = f"../{solution_type}/{workflow}/README.md"
        if link not in text:
            lines = text.splitlines(keepends=True)
            header = next((i for i, line in enumerate(lines) if line.startswith("| Entrega | Projeto | Onde começar |")), None)
            if header is None:
                raise RuntimeError("conhecimento/index.md has no project table")
            end = header + 2
            while end < len(lines) and lines[end].startswith("|"):
                end += 1
            label = {"ferramentas-web": "Aplicação web", "automacoes": "Automação",
                     "analises-e-planilhas": "Análise e planilha", "integracoes": "Integração"}[solution_type]
            lines.insert(end, f"| {label} | {workflow} | [README]({link}) |\n")
            index_path.write_text("".join(lines), encoding="utf-8")
            print(f"Atualizado {index_path}")

    print(f"Scaffold criado: {target}/README.md (Dominio: {dominio}), {target}/docs/overview.md" + (f", {target}/docs/reconciliation.md" if dominio in ("reconciliacao", "controles-financeiros") else ""))
    print("Proximos passos: preencher proposito/controles/traceabilidade, atualizar conhecimento/index.md, adicionar entrada em CHANGELOG.md#[Unreleased].")


def main():
    parser = argparse.ArgumentParser(description="Scaffold Layout B por dominio")
    parser.add_argument("workflow", help="nome hyphen-case (ex: reconciliacao-pagamentos)")
    parser.add_argument("--domain", required=True, choices=ALLOWED_DOMAINS, help="dominio do workflow (ver domain-taxonomy.md)")
    parser.add_argument("--type", required=True, choices=("ferramentas-web", "automacoes", "analises-e-planilhas", "integracoes"), help="primary deliverable folder")
    parser.add_argument("--force", action="store_true", help="sobrescreve se ja existir")
    args = parser.parse_args()
    scaffold(args.workflow, args.domain, args.type, args.force)


if __name__ == "__main__":
    main()
