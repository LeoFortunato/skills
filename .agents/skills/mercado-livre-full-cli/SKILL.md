---
name: mercado-livre-full-cli
description: "Consultar contas de vendedor no Mercado Livre via Playwright CLI e extensão oficial do Chrome. Use para (1) configurar ou reconectar a extensão no perfil desejado do Chrome, (2) consultar limite, ocupação, vagas e próxima atribuição do Full e (3) planejar cadastro, atualização e conferência de anúncios em massa via Excel."
---

# Mercado Livre Full CLI

1. Para consultar capacidade, rode `bash .agents/skills/mercado-livre-full-cli/scripts/playwright.sh capacidade-full` na raiz do repositório. A saída resume as duas faixas de armazenamento. `null` indica dado que o painel não permitiu confirmar.
2. Para primeira conexão, sessão fechada, login ou erro da extensão, leia [Configuração e uso](references/configuracao.md). Valide com a rotina acima.
3. Para conta incorreta ou layout desconhecido, pare. Peça correção do perfil ou examine somente a seção de capacidade. Use a trilha visual em caso de interface que exija verificação. Para viabilidade e operação de motopeças, use a skill [Mercado Livre Full Motopeças](../mercado-livre-full-motopecas/SKILL.md).

Para cadastro em massa, consulte o guia de planilhas ou modelo oficial do repositório ativo (quando presente). A primeira etapa é verificar o modelo oficial por código e planejar a validação local. Trate o envio do arquivo como ação de publicação ou alteração, sujeita a autorização específica.

Ao receber “Quantas vagas tenho para peças pequenas e médias no Full?”, retorne vagas, ocupação, limite e a data de atribuição quando disponível.

## Segurança

> **Acesso à sessão logada.** Conecte somente a extensão oficial no perfil de Chrome da conta desejada. Autorize uma aba dedicada à consulta. Confirme o indicador de conta antes de ler o painel.

- [ ] Conta do vendedor e aba do domínio do Mercado Livre verificadas. Use modo leitura para consulta e preparação.
- [ ] Use uma autorização pontual na extensão. Faça login e MFA no navegador com o usuário quando necessário.
- [ ] Nunca exporte ou registre senha, cookie, token, estado de autenticação, documento fiscal ou dados de cliente. Evite snapshots completos.
- [ ] Desconecte ao terminar se a CLI ainda estiver anexada. A sessão do Chrome continua aberta.
