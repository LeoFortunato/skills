# Configuração e uso

Use Node.js com `npx`. O script chama `@playwright/cli@0.1.25` e mantém o estado operacional da CLI no cache local do usuário, fora do repositório (com sobrescrita opcional via `ML_PLAYWRIGHT_SESSION` e `ML_PLAYWRIGHT_WORK_DIR`). Os comandos abaixo partem da raiz do repositório ativo.

1. No Chrome, selecione o perfil da conta de vendedor desejada e instale a [Playwright Extension oficial](https://chromewebstore.google.com/detail/playwright-extension/mmlmfjhmonkocbjadbfplnigmagldckm).
2. Nesse perfil, abra as [Métricas de Estoque Full](https://www.mercadolivre.com.br/metricas/stock-full). Entre manualmente na conta se precisar.
3. Execute:

   ```sh
   bash .agents/skills/mercado-livre-full-cli/scripts/playwright.sh versao
   bash .agents/skills/mercado-livre-full-cli/scripts/playwright.sh conectar
   ```

   No seletor da extensão, confirme o perfil correto e autorize uma aba nova em branco para esta sessão. A CLI usa essa aba no diagnóstico inicial e a rotina abre as Métricas Full no perfil já autenticado. A CLI se desconecta após dois minutos sem comandos. Refaça a conexão se ela expirar.

4. Consulte e encerre:

   ```sh
   bash .agents/skills/mercado-livre-full-cli/scripts/playwright.sh capacidade-full
   bash .agents/skills/mercado-livre-full-cli/scripts/playwright.sh desconectar
   ```

> **A extensão opera na aba autenticada.** Mantenha o login no Chrome. Use a conexão local pela extensão, com acesso pontual à aba selecionada. Não salve `auth.json` nem exponha uma porta de depuração.

## Interpretação

- `ok`. Retorna limite, ocupação e vagas por faixa. Quando o painel exibe entrada pendente, o cálculo de vagas desconta essas unidades. O valor fica desconhecido quando a interface não mostra vagas nem os dados completos para calculá-las. A próxima atribuição vem do texto do painel.
- `cli_indisponivel`. Confirme a versão e refaça a conexão no perfil de Chrome configurado.
- `aba_incorreta`, `conta_incorreta` ou `login_ou_conta_nao_verificada`. Confira no Chrome qual aba foi selecionada e se a conta de vendedor correta está ativa.
- `login_necessario`. Conclua o login diretamente no Chrome.
- `capacidade_nao_encontrada`. Confira manualmente a seção **Uso dos seus espaços para** e retome a manutenção dos seletores se o painel tiver mudado.

A rotina usa uma única execução de `run-code --raw` e lê só os blocos necessários. Ao investigar uma falha, limite a leitura à seção pertinente. [Anexar e desconectar a CLI](https://playwright.dev/agent-cli/commands/attach)
