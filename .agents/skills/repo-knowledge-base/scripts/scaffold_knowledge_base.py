#!/usr/bin/env python3
"""Scaffold root knowledge base and opportunity backlog. Agnostic to company/LLM/harness."""
import pathlib
import datetime

ROOT = pathlib.Path(__file__).resolve().parents[4]
if not (ROOT / "AGENTS.md").exists():
    ROOT = pathlib.Path.cwd()

TEMPLATES = pathlib.Path(__file__).parent.parent / "assets" / "templates"


def load(name):
    p = TEMPLATES / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def render(text, extra=None):
    date = datetime.date.today().isoformat()
    out = text.replace("{{date}}", date).replace("{{repo-name}}", ROOT.name).replace("{{layout}}", "B")
    if extra:
        for k, v in extra.items():
            out = out.replace(k, v)
    return out


def ensure(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(content, encoding="utf-8")
        print(f"Criado {path}")
        return True
    else:
        print(f"Ja existe {path} — mantido")
        return False


def main():
    date = datetime.date.today().isoformat()
    # Root knowledge base templates
    kb_readme_tpl = load("knowledge-base-readme.md") or "# Base de Conhecimento\n"
    kb_empresa_tpl = load("knowledge-base-empresa.md") or "# {{empresa-nome}}\n"
    kb_matriz_tpl = load("knowledge-base-matriz.md") or "# Matriz\n"
    kb_gloss_tpl = load("glossario.md") or "# Glossario\n"
    opp_backlog_tpl = load("oportunidades-backlog.md") or "# Backlog\n"

    ensure(ROOT / "conhecimento" / "knowledge-base" / "README.md", render(kb_readme_tpl, {"{{empresa-slug}}": "empresa-exemplo"}))
    # Copyable template
    ensure(ROOT / "conhecimento" / "knowledge-base" / "empresas" / "_template.md", render(kb_empresa_tpl, {"{{empresa-nome}}": "Empresa Exemplo", "{{empresa-slug}}": "empresa-exemplo"}))
    # Initial example if empty
    empresas_dir = ROOT / "conhecimento" / "knowledge-base" / "empresas"
    has_real = any(p.name != "_template.md" for p in empresas_dir.glob("*.md")) if empresas_dir.exists() else False
    if not has_real:
        ensure(empresas_dir / "empresa-exemplo.md", render(kb_empresa_tpl, {"{{empresa-nome}}": "Empresa Exemplo", "{{empresa-slug}}": "empresa-exemplo"}))
    ensure(ROOT / "conhecimento" / "knowledge-base" / "matriz-sistemas.md", render(kb_matriz_tpl, {"{{empresa-slug}}": "empresa-exemplo"}))
    ensure(ROOT / "conhecimento" / "knowledge-base" / "glossario.md", kb_gloss_tpl)
    ensure(ROOT / "conhecimento" / "oportunidades" / "backlog.md", render(opp_backlog_tpl))

    # Update conhecimento/index.md if present; append transversal sections if missing
    index = ROOT / "conhecimento" / "index.md"
    if index.exists():
        txt = index.read_text(encoding="utf-8")
        changed = False
        if "Base de Conhecimento" not in txt:
            txt = txt.rstrip() + "\n\n## Base de Conhecimento\n- [Empresas](knowledge-base/empresas/) — fichas por empresa (Ambos)\n- [Matriz de sistemas](knowledge-base/matriz-sistemas.md)\n- [Glossario](knowledge-base/glossario.md)\n"
            changed = True
        if "Oportunidades" not in txt:
            txt = txt.rstrip() + "\n\n## Oportunidades\n- [Backlog](oportunidades/backlog.md) — backlog simples\n"
            changed = True
        if changed:
            index.write_text(txt, encoding="utf-8")
            print(f"Atualizado {index} com secoes transversais")
    else:
        # Create base index with transversals (avoid placeholder rows to prevent orphans)
        idx_tpl = load("docs-index.md")
        if idx_tpl:
            content = render(idx_tpl, {"{{workflow}}": "exemplo-workflow", "{{dominio}}": "mapping", "{{reconciliation-link}}": ""})
            # Remove placeholder row if no workflows exist yet
            content = content.replace("| exemplo-workflow | mapping | [descrever] | [README](exemplo-workflow/README.md) · [overview](exemplo-workflow/docs/overview.md) | ativo |\n", "")
            content = content.replace("| {{workflow}} | {{dominio}} | [descrever] | [README]({{workflow}}/README.md) · [overview]({{workflow}}/docs/overview.md){{reconciliation-link}} | ativo |\n", "")
            ensure(index, content)

    print("Scaffold base de conhecimento + oportunidades concluido. Proximos passos: preencher fichas de empresas reais, matriz e backlog OPP-001; atualizar conhecimento/index.md; adicionar CHANGELOG.")


if __name__ == "__main__":
    main()
