# Testing and Banking Integration Pitfalls

## Best Practices

### CPF/CNPJ Handling
- ✅ Always validate before storing
- ✅ Store in cleaned format (numbers only)
- ✅ Format for display using helper functions
- ✅ Index CPF/CNPJ columns for performance
- ✅ Handle null values properly (not all entities require tax ID)

### Boleto Generation
- ✅ Use FEBRABAN standards for barcode
- ✅ Validate all required fields before generation
- ✅ Store nosso_numero (bank reference) for tracking
- ✅ Generate PDF asynchronously for better performance
- ✅ Implement proper late fee calculations

### PIX Integration
- ✅ Cache OAuth tokens to reduce API calls
- ✅ Handle token expiration gracefully
- ✅ Implement webhook for payment notifications
- ✅ Set reasonable expiration times (default 1 hour)
- ✅ Log all API interactions for debugging

### Parcelamento
- ✅ Use Decimal for all monetary calculations
- ✅ Round using ROUND_HALF_UP for consistency
- ✅ Adjust last installment for rounding differences
- ✅ Support both simple and compound interest
- ✅ Validate minimum installment amounts

### Database
- ✅ Use ptBR naming for Brazilian-specific fields
- ✅ Add check constraints for status fields
- ✅ Index frequently queried columns (CPF, status, dates)
- ✅ Use DECIMAL(10,2) for currency values
- ✅ Store dates without timezone for due dates

## Testing Strategy

```python
# tests/domain/modules/shared/test_cpf_cnpj_validator.py
def test_validate_valid_cpf():
    """Test valid CPF validation."""
    assert CPFCNPJValidator.validate_cpf("12345678909") is True
    assert CPFCNPJValidator.validate_cpf("123.456.789-09") is True

def test_validate_invalid_cpf():
    """Test invalid CPF validation."""
    assert CPFCNPJValidator.validate_cpf("11111111111") is False
    assert CPFCNPJValidator.validate_cpf("12345678900") is False

def test_validate_valid_cnpj():
    """Test valid CNPJ validation."""
    assert CPFCNPJValidator.validate_cnpj("11222333000181") is True

# tests/domain/modules/boleto/test_barcode.py
def test_generate_barcode():
    """Test boleto barcode generation."""
    codigo = BoletoBarcode.generate(
        banco="001",
        moeda="9",
        data_vencimento=date(2024, 12, 31),
        valor=Decimal("100.00"),
        campo_livre="1234567890123456789012345",
    )
    assert len(codigo) == 44
    assert codigo[0:3] == "001"  # Bank code
    assert codigo[3] == "9"  # Currency

# tests/domain/modules/parcelamento/test_calculator.py
def test_calculate_parcelas_without_interest():
    """Test simple installment calculation."""
    parcelas = ParcelamentoCalculator.calculate_parcelas(
        valor_total=Decimal("1000.00"),
        numero_parcelas=10,
        taxa_juros_mensal=Decimal("0"),
    )
    assert len(parcelas) == 10
    assert all(p["valor"] == Decimal("100.00") for p in parcelas)
```

## Common Pitfalls

1. **Floating Point for Currency**
   - ❌ Never use `float` for money
   - ✅ Always use `Decimal` type

2. **CPF/CNPJ Formatting in Database**
   - ❌ Don't store formatted values (with dots/dashes)
   - ✅ Store cleaned numeric values, format on display

3. **Timezone Issues**
   - ❌ Don't use timezone-aware dates for vencimento
   - ✅ Use plain `date` type for due dates

4. **Rounding Errors**
   - ❌ Don't ignore cents in installment calculations
   - ✅ Adjust last installment for rounding differences

5. **API Token Management**
   - ❌ Don't request new token for every API call
   - ✅ Cache tokens and refresh before expiration

## References

- [FEBRABAN Barcode Standard](https://portal.febraban.org.br/)
- [Banco do Brasil PIX API](https://developers.bb.com.br/)
- [CPF Validation Algorithm](http://www.receita.fazenda.gov.br/)
- [CNPJ Validation Algorithm](http://www.receita.fazenda.gov.br/)
- [Brazilian Central Bank - PIX](https://www.bcb.gov.br/estabilidadefinanceira/pix)

## Production Examples

Based on patterns from:
- **GEFIN Backend**: Boleto, PIX, and parcelamento implementations
- **Brazilian Banking Standards**: FEBRABAN compliance
- **Banco do Brasil API**: Production-tested PIX integration
