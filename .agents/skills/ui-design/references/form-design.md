# Design de Formulários e Controles de Entrada

Padrões para criação de formulários operacionais, consulta de parâmetros tributários e simulações fiscais.

## 1. Estrutura e Escaneabilidade

- **Coluna Única ou Seções Lógicas:** Organize campos em grupos temáticos com cabeçalhos claros (ex.: "Dados da Importação", "Parâmetros Fiscais", "Resultados").
- **Largura dos Campos como Dica de Preenchimento:** A largura do campo deve refletir o dado esperado (ex.: NCM com 8 a 10 caracteres deve ser um campo curto; razão social deve ser largo).
- **Rótulos Sempre Visíveis:** Nunca use apenas `placeholder` como rótulo; o placeholder desaparece ao digitar e prejudica a usabilidade e acessibilidade. Coloque o `<label>` sempre acima do campo.

## 2. Tipos de Campos e Formatação

| Tipo de Dado | Elemento HTML / Atributos | Observação |
|---|---|---|
| NCM (8 dígitos) | `<input type="text" maxlength="10" placeholder="0000.00.00">` | Aceitar máscara ou digitação pura |
| Valores Monetários | `<input type="number" step="0.01" min="0">` | Prefixo `R$` ou `US$` visual em label ou badge |
| Alíquotas (%) | `<input type="number" step="0.01" min="0" max="100">` | Sufixo `%` visual |
| Seleção de Poucas Opções (≤ 4) | `<div role="radiogroup">` com radio buttons | Todas as opções visíveis reduzem cliques |
| Seleção de Múltiplas Opções (> 4) | `<select>` nativo | Simples, confiável e acessível em qualquer dispositivo |

## 3. Validação e Feedback

- **Validação inline amigável:** Valide no evento de perda de foco (`blur`) ou ao submeter.
- **Posicionamento de Erros:** Exiba mensagens de erro diretamente abaixo do campo correspondente, em texto legível e cor semântica de erro.
- **Acessibilidade:** Vincule rótulo e campo via `for` e `id`. Em campos com erro, inclua `aria-invalid="true"` e aponte a mensagem com `aria-describedby="id-do-erro"`.
