# Boleto Bancário and Barcode Generation

### 2. Boleto Entity and Generation

```python
# src/domain/modules/boleto/entity.py
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal

@dataclass
class Boleto:
    """Boleto bancário domain entity.

    Represents a Brazilian bank slip payment.
    """
    id: int | None
    numero_documento: str  # Document number
    valor_principal: Decimal  # Principal amount
    valor_desconto: Decimal  # Discount amount
    valor_multa: Decimal  # Late fee
    valor_juros: Decimal  # Interest
    data_vencimento: date  # Due date
    data_emissao: date  # Issue date
    nosso_numero: str  # Bank's reference number
    codigo_barras: str  # Barcode number
    linha_digitavel: str  # Typeable line
    pagador_cpf_cnpj: str  # Payer tax ID
    pagador_nome: str  # Payer name
    pagador_endereco: str | None  # Payer address
    beneficiario_nome: str  # Beneficiary name
    beneficiario_cpf_cnpj: str  # Beneficiary tax ID
    instrucoes: str | None  # Payment instructions
    created_at: datetime
    status: str = "PENDENTE"  # PENDENTE, PAGO, CANCELADO, VENCIDO

    @property
    def valor_total(self) -> Decimal:
        """Calculate total amount including fees."""
        return (
            self.valor_principal
            + self.valor_multa
            + self.valor_juros
            - self.valor_desconto
        )

    @property
    def esta_vencido(self) -> bool:
        """Check if boleto is past due date."""
        return date.today() > self.data_vencimento

    def aplicar_multa_juros(self, dias_atraso: int) -> None:
        """Apply late fees based on days overdue.

        Business rule: 2% late fee + 0.033% daily interest.
        """
        if dias_atraso > 0:
            # 2% late fee
            self.valor_multa = self.valor_principal * Decimal("0.02")
            # 0.033% daily interest (1% per month / 30 days)
            self.valor_juros = (
                self.valor_principal * Decimal("0.00033") * dias_atraso
            )


# src/domain/modules/boleto/generator.py
from abc import ABC, abstractmethod
from src.domain.modules.boleto.entity import Boleto

class IBoletoGenerator(ABC):
    """Abstract interface for boleto generation."""

    @abstractmethod
    async def generate_barcode(self, boleto: Boleto) -> str:
        """Generate barcode number for boleto."""
        pass

    @abstractmethod
    async def generate_linha_digitavel(self, codigo_barras: str) -> str:
        """Generate typeable line from barcode."""
        pass

    @abstractmethod
    async def generate_pdf(self, boleto: Boleto) -> bytes:
        """Generate PDF file for boleto."""
        pass
```

### 3. Boleto Barcode Generation

```python
# src/domain/modules/boleto/barcode.py
from decimal import Decimal
from datetime import date

class BoletoBarcode:
    """Generate boleto barcode using FEBRABAN standards.

    Reference: FEBRABAN specification for bank slip barcodes.
    """

    # Base date for boleto calculation (October 7, 1997)
    BASE_DATE = date(1997, 10, 7)

    @staticmethod
    def calculate_fator_vencimento(data_vencimento: date) -> str:
        """Calculate fator de vencimento (due date factor).

        Days between base date and due date.
        """
        days = (data_vencimento - BoletoBarcode.BASE_DATE).days
        return str(days).zfill(4)

    @staticmethod
    def format_valor(valor: Decimal) -> str:
        """Format amount for barcode (10 digits, no decimal point)."""
        # Convert to cents and remove decimal
        valor_cents = int(valor * 100)
        return str(valor_cents).zfill(10)

    @staticmethod
    def calculate_dv_modulo11(codigo: str) -> int:
        """Calculate check digit using modulo 11 algorithm."""
        sequence = [2, 3, 4, 5, 6, 7, 8, 9]
        total = 0
        seq_idx = 0

        # Sum from right to left
        for digit in reversed(codigo):
            total += int(digit) * sequence[seq_idx % len(sequence)]
            seq_idx += 1

        remainder = total % 11
        dv = 11 - remainder

        # Special cases
        if dv == 0 or dv == 10 or dv == 11:
            return 1
        return dv

    @classmethod
    def generate(
        cls,
        banco: str,  # 3 digits
        moeda: str,  # 1 digit (9 = Real)
        data_vencimento: date,
        valor: Decimal,
        campo_livre: str,  # 25 digits (bank-specific)
    ) -> str:
        """Generate 44-digit barcode.

        Format: AAABC.CCCCDE.EEEEE.EEEEEE.FFFFF.FFFFFF.G.HHHH.IIIIIIIIII
        - AAA: Bank code (3 digits)
        - B: Currency code (1 digit, always 9 for BRL)
        - G: Check digit (1 digit)
        - HHHH: Due date factor (4 digits)
        - IIIIIIIIII: Amount (10 digits)
        - Campo livre: 25 digits (bank-specific)
        """
        # Build barcode without check digit
        fator_vencimento = cls.calculate_fator_vencimento(data_vencimento)
        valor_formatado = cls.format_valor(valor)

        # Initial code without DV
        codigo_sem_dv = (
            f"{banco}{moeda}{fator_vencimento}{valor_formatado}{campo_livre}"
        )

        # Calculate check digit
        dv = cls.calculate_dv_modulo11(codigo_sem_dv)

        # Final barcode with DV in position 5
        codigo_barras = f"{banco}{moeda}{dv}{fator_vencimento}{valor_formatado}{campo_livre}"

        return codigo_barras

    @staticmethod
    def generate_linha_digitavel(codigo_barras: str) -> str:
        """Generate typeable line from barcode.

        Splits barcode into 5 fields with check digits.
        Format: AAAAA.AAAAA BBBBB.BBBBBB CCCCC.CCCCCC D EEEEEEEEEEEEE
        """
        # Extract parts from barcode
        banco_moeda = codigo_barras[0:4]
        dv_geral = codigo_barras[4]
        campo_livre = codigo_barras[19:44]
        fator_vencimento = codigo_barras[5:9]
        valor = codigo_barras[9:19]

        # Field 1: Bank + Currency + first 5 of campo livre
        campo1 = banco_moeda + campo_livre[0:5]
        dv1 = BoletoBarcode.calculate_dv_modulo10(campo1)
        campo1_formatado = f"{campo1[0:5]}.{campo1[5:]}{dv1}"

        # Field 2: Next 10 digits of campo livre
        campo2 = campo_livre[5:15]
        dv2 = BoletoBarcode.calculate_dv_modulo10(campo2)
        campo2_formatado = f"{campo2[0:5]}.{campo2[5:]}{dv2}"

        # Field 3: Last 10 digits of campo livre
        campo3 = campo_livre[15:25]
        dv3 = BoletoBarcode.calculate_dv_modulo10(campo3)
        campo3_formatado = f"{campo3[0:5]}.{campo3[5:]}{dv3}"

        # Field 4: General check digit
        campo4 = dv_geral

        # Field 5: Due date factor + amount
        campo5 = fator_vencimento + valor

        return f"{campo1_formatado} {campo2_formatado} {campo3_formatado} {campo4} {campo5}"

    @staticmethod
    def calculate_dv_modulo10(codigo: str) -> int:
        """Calculate check digit using modulo 10 algorithm."""
        sequence = [2, 1]
        total = 0
        seq_idx = 0

        for digit in reversed(codigo):
            produto = int(digit) * sequence[seq_idx % 2]
            # If product > 9, sum digits
            total += produto if produto < 10 else sum(int(d) for d in str(produto))
            seq_idx += 1

        remainder = total % 10
        return 0 if remainder == 0 else 10 - remainder
```


### Boleto Table (ptBR naming)

```sql
CREATE TABLE boleto (
    id SERIAL PRIMARY KEY,
    numero_documento VARCHAR(20) NOT NULL UNIQUE,
    valor_principal DECIMAL(10, 2) NOT NULL,
    valor_desconto DECIMAL(10, 2) DEFAULT 0,
    valor_multa DECIMAL(10, 2) DEFAULT 0,
    valor_juros DECIMAL(10, 2) DEFAULT 0,
    data_vencimento DATE NOT NULL,
    data_emissao DATE NOT NULL DEFAULT CURRENT_DATE,
    nosso_numero VARCHAR(20) NOT NULL UNIQUE,
    codigo_barras VARCHAR(44) NOT NULL,
    linha_digitavel VARCHAR(54) NOT NULL,
    pagador_cpf_cnpj VARCHAR(14) NOT NULL,
    pagador_nome VARCHAR(100) NOT NULL,
    pagador_endereco TEXT,
    beneficiario_nome VARCHAR(100) NOT NULL,
    beneficiario_cpf_cnpj VARCHAR(14) NOT NULL,
    instrucoes TEXT,
    status VARCHAR(20) DEFAULT 'PENDENTE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_status CHECK (status IN ('PENDENTE', 'PAGO', 'CANCELADO', 'VENCIDO'))
);

CREATE INDEX idx_boleto_cpf_cnpj ON boleto(pagador_cpf_cnpj);
CREATE INDEX idx_boleto_vencimento ON boleto(data_vencimento);
CREATE INDEX idx_boleto_status ON boleto(status);
```


### Boleto Endpoints

```python
# src/api/path/boleto.py
from fastapi import APIRouter, Depends, HTTPException, status
from dependency_injector.wiring import inject, Provide

from src.api.schemas.boleto import BoletoCreateRequest, BoletoResponse
from src.domain.modules.boleto.service import IBoletoService
from src.config.dependency import Container

router = APIRouter(prefix="/v1/boletos", tags=["boletos"])

@router.post("/", response_model=BoletoResponse, status_code=status.HTTP_201_CREATED)
@inject
async def create_boleto(
    request: BoletoCreateRequest,
    service: IBoletoService = Depends(Provide[Container.boleto_service]),
):
    """Create new boleto bank slip."""
    boleto = await service.create_boleto(
        valor_principal=request.valor_principal,
        data_vencimento=request.data_vencimento,
        pagador_cpf_cnpj=request.pagador_cpf_cnpj,
        pagador_nome=request.pagador_nome,
    )
    return BoletoResponse.from_entity(boleto)

@router.get("/{boleto_id}/pdf")
@inject
async def download_boleto_pdf(
    boleto_id: int,
    service: IBoletoService = Depends(Provide[Container.boleto_service]),
):
    """Download boleto PDF file."""
    pdf_bytes = await service.generate_pdf(boleto_id)

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=boleto_{boleto_id}.pdf"},
    )
```
