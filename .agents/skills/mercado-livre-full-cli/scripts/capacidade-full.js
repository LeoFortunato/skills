async (page) => {
  const source = 'https://www.mercadolivre.com.br/metricas/stock-full';
  const allowedOrigins = [
    'https://www.mercadolivre.com.br',
    'https://vendedores.mercadolivre.com.br',
  ];
  const sessionStatus = async () => {
    const url = new URL(page.url());
    if (/^(?:www\.)?mercadolibre\.com$/.test(url.hostname) && /\/login\b/.test(url.pathname)) {
      return 'login_necessario';
    }
    if (!allowedOrigins.includes(url.origin)) return 'aba_incorreta';
    if (/\/(?:login|jms)\b/.test(url.pathname)) return 'login_necessario';

    const account = page.getByRole('button', { name: /, menu$/i }).first();
    try {
      await account.waitFor({ state: 'visible', timeout: 5000 });
      return 'ok';
    } catch {
      if (new URL(page.url()).pathname.includes('/login')) return 'login_necessario';
    }
    return 'login_ou_conta_nao_verificada';
  };

  if (page.url() === 'about:blank') {
    await page.goto(source, { waitUntil: 'domcontentloaded', timeout: 15000 });
  } else {
    const initialStatus = await sessionStatus();
    if (initialStatus !== 'ok') return { status: initialStatus };
    if (new URL(page.url()).pathname !== '/metricas/stock-full') {
      await page.goto(source, { waitUntil: 'domcontentloaded', timeout: 15000 });
    }
  }

  const capacityHeading = page.getByRole('heading', { name: /^Uso dos seus espaços para /i });
  try {
    await capacityHeading.waitFor({ state: 'visible', timeout: 8000 });
  } catch {
    const status = await sessionStatus();
    return { status: status === 'ok' ? 'capacidade_nao_encontrada' : status };
  }
  const currentStatus = await sessionStatus();
  if (currentStatus !== 'ok') return { status: currentStatus };

  const bands = await capacityHeading.evaluate((heading) => {
    const small = /Pequenos e médios\s*:/i;
    const large = /Grandes e extragrandes\s*:/i;
    for (let block = heading.parentElement; block && !block.matches('main, [role=main], body'); block = block.parentElement) {
      const text = block.innerText;
      const smallAt = text.search(small);
      const largeAt = text.search(large);
      if (smallAt >= 0 && largeAt > smallAt) {
        return [text.slice(smallAt, largeAt), text.slice(largeAt)];
      }
    }
    return [];
  });

  const readBand = (text) => {
    const units = text?.match(/([\d.]+)\s*un\.\s*de\s*([\d.]+)\s*un\./i);
    if (!units) return null;
    const count = (value) => Number(value.replace(/\./g, ''));
    const [ocupadas, limite] = units.slice(1).map(count);
    const pending = text.match(/Entrada pendente\s+([\d.]+)\s*un\./i);
    const visibleAvailable = text.match(/(?:Espaço disponível|Disponível)\s+([\d.]+)\s*un\./i);
    const disponiveis = /Sem espaço disponível/i.test(text) ? 0
      : visibleAvailable ? count(visibleAvailable[1])
      : pending ? Math.max(0, limite - ocupadas - count(pending[1]))
      : null;
    return { limite, ocupadas, disponiveis };
  };

  const pequenos_medios = readBand(bands[0]);
  const grandes_extragrandes = readBand(bands[1]);
  if (!pequenos_medios || !grandes_extragrandes) return { status: 'capacidade_nao_encontrada' };

  const next = page.getByText(/O dia .+ é a data de atribuição do seu espaço para /i).first();
  const date = await next.isVisible() ? (await next.innerText()).match(/O dia (\d{1,2} de \p{L}+) é a data/iu)?.[1] : null;
  return {
    status: 'ok',
    pequenos_medios,
    grandes_extragrandes,
    proxima_atribuicao: date ?? null,
    fonte: source,
  };
}
