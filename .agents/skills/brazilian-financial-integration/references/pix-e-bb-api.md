# Pix and Banco do Brasil API Integration

### 4. PIX Payment Integration

```python
# src/domain/modules/pix/entity.py
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

@dataclass
class CobrancaPix:
    """PIX charge entity.

    Represents a PIX instant payment charge.
    """
    id: int | None
    txid: str  # Transaction ID (26-35 characters)
    chave_pix: str  # PIX key (CPF, CNPJ, email, phone, or random)
    valor: Decimal
    descricao: str | None
    qrcode_texto: str  # QR code text (EMV format)
    qrcode_imagem: str | None  # Base64 encoded image
    expiracao: int  # Expiration in seconds
    pagador_cpf_cnpj: str | None
    status: str  # ATIVA, CONCLUIDA, REMOVIDA_PELO_USUARIO_RECEBEDOR
    created_at: datetime
    paid_at: datetime | None = None

    @property
    def is_expired(self) -> bool:
        """Check if PIX charge has expired."""
        if self.status != "ATIVA":
            return False
        elapsed = (datetime.now() - self.created_at).total_seconds()
        return elapsed > self.expiracao


# src/domain/modules/pix/payment_strategy.py
from abc import ABC, abstractmethod
from src.domain.modules.pix.entity import CobrancaPix

class IPixPaymentStrategy(ABC):
    """Abstract interface for PIX payment processing."""

    @abstractmethod
    async def create_charge(
        self,
        valor: Decimal,
        chave_pix: str,
        descricao: str | None = None,
        expiracao: int = 3600,
    ) -> CobrancaPix:
        """Create PIX charge with QR code."""
        pass

    @abstractmethod
    async def check_payment_status(self, txid: str) -> str:
        """Check payment status by transaction ID."""
        pass

    @abstractmethod
    async def cancel_charge(self, txid: str) -> bool:
        """Cancel active PIX charge."""
        pass
```

### 5. Banco do Brasil PIX API Adapter

```python
# src/infra/payment/bb_pix_adapter.py
import base64
import httpx
from decimal import Decimal
from datetime import datetime

from src.domain.modules.pix.entity import CobrancaPix
from src.domain.modules.pix.payment_strategy import IPixPaymentStrategy

class BancoDoBrasilPixAdapter(IPixPaymentStrategy):
    """Banco do Brasil PIX API integration.

    Implements PIX payment processing using BB's API.
    Reference: https://developers.bb.com.br/
    """

    def __init__(
        self,
        client_id: str,
        client_secret: str,
        developer_key: str,
        gw_dev_app_key: str,
        base_url: str = "https://api.bb.com.br/pix/v2",
    ):
        self.client_id = client_id
        self.client_secret = client_secret
        self.developer_key = developer_key
        self.gw_dev_app_key = gw_dev_app_key
        self.base_url = base_url
        self._token: str | None = None
        self._token_expires_at: datetime | None = None

    async def _get_access_token(self) -> str:
        """Obtain OAuth2 access token from BB."""
        if self._token and self._token_expires_at > datetime.now():
            return self._token

        auth_url = "https://oauth.bb.com.br/oauth/token"
        headers = {
            "Authorization": f"Basic {self._encode_credentials()}",
            "Content-Type": "application/x-www-form-urlencoded",
        }
        data = {"grant_type": "client_credentials", "scope": "cob.read cob.write"}

        async with httpx.AsyncClient() as client:
            response = await client.post(auth_url, headers=headers, data=data)
            response.raise_for_status()
            token_data = response.json()

        self._token = token_data["access_token"]
        expires_in = token_data["expires_in"]
        self._token_expires_at = datetime.now() + timedelta(seconds=expires_in)

        return self._token

    def _encode_credentials(self) -> str:
        """Encode client credentials for Basic Auth."""
        credentials = f"{self.client_id}:{self.client_secret}"
        return base64.b64encode(credentials.encode()).decode()

    async def create_charge(
        self,
        valor: Decimal,
        chave_pix: str,
        descricao: str | None = None,
        expiracao: int = 3600,
    ) -> CobrancaPix:
        """Create PIX charge using BB API.

        Returns CobrancaPix with QR code data.
        """
        token = await self._get_access_token()
        txid = self._generate_txid()

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "X-Developer-Application-Key": self.developer_key,
            "gw-dev-app-key": self.gw_dev_app_key,
        }

        payload = {
            "calendario": {"expiracao": expiracao},
            "devedor": {},  # Optional payer info
            "valor": {"original": f"{valor:.2f}"},
            "chave": chave_pix,
            "solicitacaoPagador": descricao or "Pagamento via PIX",
        }

        url = f"{self.base_url}/cob/{txid}"

        async with httpx.AsyncClient() as client:
            response = await client.put(url, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()

        # Get QR code
        qrcode_url = f"{self.base_url}/cob/{txid}/qrcode"
        async with httpx.AsyncClient() as client:
            qr_response = await client.get(qrcode_url, headers=headers)
            qr_response.raise_for_status()
            qr_data = qr_response.json()

        return CobrancaPix(
            id=None,
            txid=txid,
            chave_pix=chave_pix,
            valor=valor,
            descricao=descricao,
            qrcode_texto=qr_data["qrcode"],
            qrcode_imagem=qr_data.get("imagemQrcode"),
            expiracao=expiracao,
            pagador_cpf_cnpj=None,
            status=data["status"],
            created_at=datetime.now(),
        )

    async def check_payment_status(self, txid: str) -> str:
        """Check PIX charge status."""
        token = await self._get_access_token()
        headers = {
            "Authorization": f"Bearer {token}",
            "X-Developer-Application-Key": self.developer_key,
            "gw-dev-app-key": self.gw_dev_app_key,
        }

        url = f"{self.base_url}/cob/{txid}"

        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            data = response.json()

        return data["status"]

    async def cancel_charge(self, txid: str) -> bool:
        """Cancel PIX charge (not supported by BB, returns False)."""
        # BB API doesn't support cancellation, charge expires automatically
        return False

    @staticmethod
    def _generate_txid() -> str:
        """Generate unique transaction ID (26-35 characters alphanumeric)."""
        import uuid
        return str(uuid.uuid4()).replace("-", "")[:35]
```


### PIX Table

```sql
CREATE TABLE cobranca_pix (
    id SERIAL PRIMARY KEY,
    txid VARCHAR(35) NOT NULL UNIQUE,
    chave_pix VARCHAR(100) NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    descricao TEXT,
    qrcode_texto TEXT NOT NULL,
    qrcode_imagem TEXT,
    expiracao INTEGER NOT NULL DEFAULT 3600,
    pagador_cpf_cnpj VARCHAR(14),
    status VARCHAR(50) DEFAULT 'ATIVA',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    paid_at TIMESTAMP,

    CONSTRAINT chk_pix_status CHECK (status IN ('ATIVA', 'CONCLUIDA', 'REMOVIDA_PELO_USUARIO_RECEBEDOR'))
);

CREATE INDEX idx_pix_txid ON cobranca_pix(txid);
CREATE INDEX idx_pix_status ON cobranca_pix(status);
```


### PIX Endpoints

```python
# src/api/path/pix.py
@router.post("/cobrancas", response_model=PixCobrancaResponse)
@inject
async def create_pix_charge(
    request: PixCobrancaRequest,
    service: IPixService = Depends(Provide[Container.pix_service]),
):
    """Create PIX charge with QR code."""
    cobranca = await service.create_charge(
        valor=request.valor,
        chave_pix=request.chave_pix,
        descricao=request.descricao,
        expiracao=request.expiracao or 3600,
    )
    return PixCobrancaResponse.from_entity(cobranca)

@router.get("/cobrancas/{txid}/status")
@inject
async def check_pix_status(
    txid: str,
    service: IPixService = Depends(Provide[Container.pix_service]),
):
    """Check PIX payment status."""
    status = await service.check_payment_status(txid)
    return {"txid": txid, "status": status}
```
