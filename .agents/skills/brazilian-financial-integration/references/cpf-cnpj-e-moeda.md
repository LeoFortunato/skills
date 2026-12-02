# CPF, CNPJ, and Currency Formatting

### 1. CPF/CNPJ Validation

```python
# src/domain/modules/shared/cpf_cnpj_validator.py
import re
from typing import Literal

class CPFCNPJValidator:
    """Validator for Brazilian CPF and CNPJ tax IDs.

    Implements official validation algorithms with check digits.
    """

    @staticmethod
    def clean(value: str) -> str:
        """Remove non-numeric characters from CPF/CNPJ."""
        return re.sub(r'\D', '', value)

    @staticmethod
    def validate_cpf(cpf: str) -> bool:
        """Validate CPF using official algorithm.

        Args:
            cpf: CPF string (can contain formatting)

        Returns:
            True if valid, False otherwise
        """
        cpf = CPFCNPJValidator.clean(cpf)

        # Check length
        if len(cpf) != 11:
            return False

        # Check for invalid patterns (all same digits)
        if cpf == cpf[0] * 11:
            return False

        # Check for known invalid values
        invalid_values = ['00000000000', '11111111111', '22222222222',
                         '33333333333', '44444444444', '55555555555',
                         '66666666666', '77777777777', '88888888888',
                         '99999999999']
        if cpf in invalid_values:
            return False

        # Calculate first check digit
        sum_digits = sum(int(cpf[i]) * (10 - i) for i in range(9))
        first_check = (sum_digits * 10) % 11
        first_check = 0 if first_check == 10 else first_check

        if int(cpf[9]) != first_check:
            return False

        # Calculate second check digit
        sum_digits = sum(int(cpf[i]) * (11 - i) for i in range(10))
        second_check = (sum_digits * 10) % 11
        second_check = 0 if second_check == 10 else second_check

        return int(cpf[10]) == second_check

    @staticmethod
    def validate_cnpj(cnpj: str) -> bool:
        """Validate CNPJ using official algorithm.

        Args:
            cnpj: CNPJ string (can contain formatting)

        Returns:
            True if valid, False otherwise
        """
        cnpj = CPFCNPJValidator.clean(cnpj)

        # Check length
        if len(cnpj) != 14:
            return False

        # Check for invalid patterns
        if cnpj == cnpj[0] * 14:
            return False

        # Calculate first check digit
        weights_1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
        sum_digits = sum(int(cnpj[i]) * weights_1[i] for i in range(12))
        first_check = sum_digits % 11
        first_check = 0 if first_check < 2 else 11 - first_check

        if int(cnpj[12]) != first_check:
            return False

        # Calculate second check digit
        weights_2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
        sum_digits = sum(int(cnpj[i]) * weights_2[i] for i in range(13))
        second_check = sum_digits % 11
        second_check = 0 if second_check < 2 else 11 - second_check

        return int(cnpj[13]) == second_check

    @staticmethod
    def validate(value: str) -> tuple[bool, Literal["CPF", "CNPJ", None]]:
        """Validate CPF or CNPJ automatically.

        Args:
            value: CPF or CNPJ string

        Returns:
            Tuple of (is_valid, document_type)
        """
        cleaned = CPFCNPJValidator.clean(value)

        if len(cleaned) == 11:
            return CPFCNPJValidator.validate_cpf(cleaned), "CPF"
        elif len(cleaned) == 14:
            return CPFCNPJValidator.validate_cnpj(cleaned), "CNPJ"
        else:
            return False, None

    @staticmethod
    def format_cpf(cpf: str) -> str:
        """Format CPF as XXX.XXX.XXX-XX."""
        cleaned = CPFCNPJValidator.clean(cpf)
        return f"{cleaned[:3]}.{cleaned[3:6]}.{cleaned[6:9]}-{cleaned[9:]}"

    @staticmethod
    def format_cnpj(cnpj: str) -> str:
        """Format CNPJ as XX.XXX.XXX/XXXX-XX."""
        cleaned = CPFCNPJValidator.clean(cnpj)
        return f"{cleaned[:2]}.{cleaned[2:5]}.{cleaned[5:8]}/{cleaned[8:12]}-{cleaned[12:]}"
```


### 7. Brazilian Currency and Date Helpers

```python
# src/domain/modules/shared/currency.py
from decimal import Decimal
from datetime import date

class BrazilianCurrency:
    """Brazilian Real (BRL) formatting helpers."""

    @staticmethod
    def format(valor: Decimal) -> str:
        """Format amount as Brazilian Real.

        Example: Decimal("1234.56") -> "R$ 1.234,56"
        """
        valor_str = f"{valor:,.2f}"
        # Swap , and . for Brazilian format
        valor_br = valor_str.replace(",", "X").replace(".", ",").replace("X", ".")
        return f"R$ {valor_br}"

    @staticmethod
    def parse(valor_str: str) -> Decimal:
        """Parse Brazilian Real string to Decimal.

        Example: "R$ 1.234,56" -> Decimal("1234.56")
        """
        # Remove currency symbol and spaces
        cleaned = valor_str.replace("R$", "").replace(" ", "")
        # Convert to standard format
        standard = cleaned.replace(".", "").replace(",", ".")
        return Decimal(standard)


class BrazilianDate:
    """Brazilian date formatting helpers."""

    @staticmethod
    def format(data: date) -> str:
        """Format date as DD/MM/YYYY."""
        return data.strftime("%d/%m/%Y")

    @staticmethod
    def parse(data_str: str) -> date:
        """Parse DD/MM/YYYY string to date."""
        return datetime.strptime(data_str, "%d/%m/%Y").date()

    @staticmethod
    def extenso(data: date) -> str:
        """Format date in Brazilian Portuguese long form.

        Example: date(2024, 1, 15) -> "15 de janeiro de 2024"
        """
        meses = [
            "janeiro", "fevereiro", "março", "abril", "maio", "junho",
            "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"
        ]
        dia = data.day
        mes = meses[data.month - 1]
        ano = data.year
        return f"{dia} de {mes} de {ano}"
```
