# Installment and Interest Calculation

### 6. Parcelamento (Installment) Calculation

```python
# src/domain/modules/parcelamento/calculator.py
from decimal import Decimal, ROUND_HALF_UP
from datetime import date
from dateutil.relativedelta import relativedelta

class ParcelamentoCalculator:
    """Calculate installment payments with interest.

    Implements Brazilian installment payment calculations.
    """

    @staticmethod
    def calculate_parcelas(
        valor_total: Decimal,
        numero_parcelas: int,
        taxa_juros_mensal: Decimal = Decimal("0"),
        data_primeira_parcela: date | None = None,
    ) -> list[dict]:
        """Calculate installment schedule.

        Args:
            valor_total: Total amount to be split
            numero_parcelas: Number of installments
            taxa_juros_mensal: Monthly interest rate (0.05 = 5%)
            data_primeira_parcela: First installment due date

        Returns:
            List of installment dictionaries with valor and vencimento
        """
        if data_primeira_parcela is None:
            data_primeira_parcela = date.today() + relativedelta(months=1)

        parcelas = []

        if taxa_juros_mensal == 0:
            # Simple division without interest
            valor_parcela = (valor_total / numero_parcelas).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )
            resto = valor_total - (valor_parcela * numero_parcelas)

            for i in range(numero_parcelas):
                vencimento = data_primeira_parcela + relativedelta(months=i)
                valor = valor_parcela
                # Add remaining cents to last installment
                if i == numero_parcelas - 1:
                    valor += resto

                parcelas.append({
                    "numero": i + 1,
                    "valor": valor,
                    "vencimento": vencimento,
                })
        else:
            # Price table calculation (tabela price)
            taxa = taxa_juros_mensal
            fator = ((1 + taxa) ** numero_parcelas * taxa) / (
                (1 + taxa) ** numero_parcelas - 1
            )
            valor_parcela = (valor_total * fator).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )

            saldo_devedor = valor_total

            for i in range(numero_parcelas):
                vencimento = data_primeira_parcela + relativedelta(months=i)
                juros = (saldo_devedor * taxa).quantize(
                    Decimal("0.01"), rounding=ROUND_HALF_UP
                )
                amortizacao = valor_parcela - juros

                # Last installment adjustment
                if i == numero_parcelas - 1:
                    amortizacao = saldo_devedor
                    valor_parcela = amortizacao + juros

                parcelas.append({
                    "numero": i + 1,
                    "valor": valor_parcela,
                    "valor_amortizacao": amortizacao,
                    "valor_juros": juros,
                    "saldo_devedor": saldo_devedor,
                    "vencimento": vencimento,
                })

                saldo_devedor -= amortizacao

        return parcelas

    @staticmethod
    def calculate_discount_for_pix(
        valor_total: Decimal,
        percentual_desconto: Decimal = Decimal("0.025"),  # 2.5%
    ) -> tuple[Decimal, Decimal]:
        """Calculate PIX discount.

        Args:
            valor_total: Total amount
            percentual_desconto: Discount percentage (default 2.5%)

        Returns:
            Tuple of (discounted_amount, discount_value)
        """
        desconto = (valor_total * percentual_desconto).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        valor_com_desconto = valor_total - desconto
        return valor_com_desconto, desconto
```


### Parcelamento Table

```sql
CREATE TABLE parcelamento (
    id SERIAL PRIMARY KEY,
    tipo_cobranca_id INTEGER NOT NULL,
    numero_parcelas INTEGER NOT NULL,
    valor_total DECIMAL(10, 2) NOT NULL,
    taxa_juros_mensal DECIMAL(5, 4) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (tipo_cobranca_id) REFERENCES tipo_cobranca(id)
);

CREATE TABLE parcela (
    id SERIAL PRIMARY KEY,
    parcelamento_id INTEGER,
    boleto_id INTEGER,
    pix_id INTEGER,
    numero INTEGER NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    valor_amortizacao DECIMAL(10, 2),
    valor_juros DECIMAL(10, 2),
    data_vencimento DATE NOT NULL,
    status VARCHAR(20) DEFAULT 'PENDENTE',

    FOREIGN KEY (parcelamento_id) REFERENCES parcelamento(id),
    FOREIGN KEY (boleto_id) REFERENCES boleto(id),
    FOREIGN KEY (pix_id) REFERENCES cobranca_pix(id),

    -- Constraint: parcela must have either boleto_id OR pix_id, not both
    CONSTRAINT chk_payment_method CHECK (
        (boleto_id IS NOT NULL AND pix_id IS NULL) OR
        (boleto_id IS NULL AND pix_id IS NOT NULL)
    )
);
```
