#!/usr/bin/env bash
set -euo pipefail

skill_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cli=(npx --yes --package @playwright/cli@0.1.25 playwright-cli)
session="${ML_PLAYWRIGHT_SESSION:-ml-full-cli}"
work_dir="${ML_PLAYWRIGHT_WORK_DIR:-${HOME:?}/.cache/ml-full-playwright}"

case "${1:-}" in
  versao) exec "${cli[@]}" --version ;;
  conectar|capacidade-full|desconectar) ;;
  *)
    printf '%s\n' 'Uso: playwright.sh {versao|conectar|capacidade-full|desconectar}' >&2
    exit 2
    ;;
esac

umask 077
mkdir -p -- "$work_dir"
cd -- "$work_dir"

case "$1" in
  conectar)
    exec "${cli[@]}" -s="$session" attach --extension=chrome --idle-timeout=120000 --config="$skill_dir/scripts/playwright.json"
    ;;
  capacidade-full)
    if result="$("${cli[@]}" -s="$session" --raw run-code --filename="$skill_dir/scripts/capacidade-full.js" 2>/dev/null)"; then
      printf '%s\n' "$result"
    else
      printf '%s\n' '{"status":"cli_indisponivel","acao":"confirme a conexao da extensao"}'
      exit 1
    fi
    ;;
  desconectar)
    exec "${cli[@]}" -s="$session" detach
    ;;
esac
