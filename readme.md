# 🎯 OCR Comparative Testing Project

> **Plataforma integrada para teste, comparação e avaliação de múltiplos sistemas de OCR com UI (Streamlit) e backend (FastAPI).**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.31-red.svg)](https://streamlit.io/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📑 Sumário

- [Visão Geral](#-visão-geral)
- [Principais Recursos](#-principais-recursos)
- [Arquitetura em Alto Nível](#-arquitetura-em-alto-nível)
- [Roadmap & Fases](#-roadmap--fases)
- [Estrutura de Pastas](#-estrutura-de-pastas)
- [Requisitos](#-requisitos)
- [Instalação & Setup](#-instalação--setup)
  - [Instalação dos OCR Engines](#instalação-dos-ocr-engines)
  - [Variáveis de Ambiente](#variáveis-de-ambiente)
- [Como Executar](#-como-executar)
  - [Streamlit (UI)](#streamlit-ui)
  - [FastAPI (Backend)](#fastapi-backend)
  - [Docker Compose](#docker-compose)
  - [Linha de Comando (Quickstart)](#linha-de-comando-quickstart)
- [Avaliação & Métricas](#-avaliação--métricas)
- [API (esboço rápido)](#-api-esboço-rápido)
- [Como adicionar um novo OCR](#-como-adicionar-um-novo-ocr)
- [Integração Chandra (Document Understanding)](#-integração-chandra-document-understanding)
- [Boas Práticas de Dados & Segurança](#-boas-práticas-de-dados--segurança)
- [Contribuição](#-contribuição)
- [FAQ & Troubleshooting](#-faq--troubleshooting)
- [Licença & Agradecimentos](#-licença--agradecimentos)

---

## 🌟 Visão Geral

Este projeto fornece uma **plataforma extensível** para:

- **Comparar OCRs lado a lado** (PaddleOCR, EasyOCR, Tesseract, DeepSeek OCR, além de serviços com visão/LLM como Claude Vision, GPT‑4V).
- **(Novo)** **Chandra** como opção para *document understanding* (extração estruturada, layout e campos).
- **Processar PDFs e imagens** (várias páginas, 300/600 DPI, formatos comuns).
- **Visualizar resultados** em tempo real via **Streamlit**.
- **Avaliar automaticamente** a qualidade com **LLM Judge** e **heurísticas** (CER/WER/Levenshtein).
- **Expor API REST** via **FastAPI** para integração externa.
- **Gerar relatórios** (JSON/CSV) e manter **histórico** em banco/arquivo.
- **Arquitetura modular** para incluir novos engines e estratégias de avaliação.

### Casos de uso ideais
- Times de produto comparando OCRs para documentos específicos (NF, boletos, contratos).
- Pesquisadores medindo robustez a ruído, compressão, idiomas e layouts.
- Equipes de MLOps/Engenharia avaliando custo x precisão x latência em produção.
- Pipelines que precisam de **extração de campos/estrutura** além do texto plano (Chandra).

---

## 🚀 Principais Recursos

- **Multi‑engine OCR**: PaddleOCR, EasyOCR, Tesseract, DeepSeek OCR; integrações opcionais com Claude Vision e GPT‑4V.
- **Chandra**: *document understanding* (layout, tabelas, key‑value) — pode usar OCR embutido ou consumir saídas de outros OCRs.
- **Pipeline padronizado**: pré‑processamento → OCR → pós‑processamento → agregação → avaliação.
- **Métricas**: CER, WER, Levenshtein, cobertura de tokens, confiança média (quando disponível), tempo e throughput.
- **LLM Judge**: comparação semântica/estrutural do texto extraído vs. referência (opcional).
- **Interface rica**: upload, pré‑visualização, comparação lado a lado, filtros, downloads.
- **Backend escalável**: rotas para OCR, avaliação e histórico; cache configurável.
- **Reprodutibilidade**: scripts de benchmark e suíte de testes (pytest).

---

## 🧭 Arquitetura em Alto Nível

![Arquitetura alto_nivel](docs/diagrams/ocr_evaluation_platform.svg)

---

## 📁 Estrutura de Pastas

```
ocr_project/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── docker-compose.yml
├── Dockerfile
├── LICENSE
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── components/
│   │   ├── __init__.py
│   │   ├── file_uploader.py
│   │   ├── ocr_processor.py
│   │   ├── results_display.py
│   │   └── metrics.py
│   ├── pages/
│   │   ├── home.py
│   │   ├── compare.py
│   │   ├── history.py
│   │   └── settings.py
│   ├── assets/
│   │   ├── style.css
│   │   ├── logo.png
│   │   └── icons/
│   └── cache/.gitkeep
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── evaluator.py
│   ├── llm_judge.py
│   ├── heuristics.py
│   ├── models.py
│   ├── database.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── ocr_routes.py
│   │   ├── evaluation_routes.py
│   │   └── health_routes.py
│   ├── middleware/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── logging.py
│   └── services/
│       ├── __init__.py
│       ├── ocr_service.py
│       ├── evaluation_service.py
│       ├── cache_service.py
│       └── chandra_service.py      # 👈 adapter/cliente para Chandra
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── API_REFERENCE.md
│   ├── OCR_COMPARISON.md
│   ├── DEPLOYMENT.md
│   ├── TROUBLESHOOTING.md
│   ├── CONTRIBUTING.md
│   └── diagrams/
│       ├── architecture.png
│       ├── workflow.png
│       └── database_schema.png
│
├── examples/
│   ├── sample_images/
│   │   ├── invoice.png
│   │   ├── receipt.jpg
│   │   └── business_card.png
│   ├── sample_pdfs/
│   │   ├── multi_page.pdf
│   │   └── scanned.pdf
│   ├── example_outputs.json
│   ├── quickstart.py
│   └── benchmark_suite.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_ocr_engines.py
│   ├── test_pdf_processor.py
│   ├── test_image_processor.py
│   ├── test_evaluator.py
│   ├── test_api.py
│   ├── test_integration.py
│   └── fixtures/
│       ├── sample_images/
│       └── sample_pdfs/
│
├── scripts/
│   ├── setup.sh
│   ├── run_streamlit.sh
│   ├── run_backend.sh
│   ├── run_tests.sh
│   ├── deploy.sh
│   ├── cleanup.sh
│   └── benchmark.sh
│
├── data/
│   ├── uploads/.gitkeep
│   ├── outputs/.gitkeep
│   └── cache/.gitkeep
│
├── logs/
│   ├── app.log
│   ├── backend.log
│   └── ocr_processing.log
│
└── notebooks/
    ├── analysis.ipynb
    ├── benchmarks.ipynb
    └── visualization.ipynb
```
## 📚 Documentação

- Visão do projeto: [`docs/00-vision.md`](docs/00-vision.md)
- Visão de arquitetura: [`docs/01-architecture-overview.md`](docs/01-architecture-overview.md)

---

## 🧰 Requisitos

### Sistema Operacional
- Linux (Ubuntu 20.04+)
- macOS (10.15+)
- Windows 10/11 (recomendado WSL2)

### Software Requerido
| Componente     | Versão  | Propósito                |
|----------------|---------|--------------------------|
| **Python**     | 3.9+    | Linguagem principal      |
| **pip**        | 23.0+   | Gerenciador de pacotes   |
| **Git**        | 2.30+   | Controle de versão       |
| **Docker**     | 20.10+  | (opcional) Container     |
| **PostgreSQL** | 13+     | (opcional) Banco de dados|
| **Poppler**    | latest  | Necessário para pdf2image|
| **Tesseract**  | 5.x     | Engine OCR (opcional)    |

### OCR / DU Engines suportados
| Engine           | Tipo                         | Repositório/Doc                           | Idiomas | Velocidade | Precisão | Custo |
|------------------|------------------------------|--------------------------------------------|---------|-----------:|---------:|------:|
| PaddleOCR        | OCR                          | https://github.com/PaddlePaddle/PaddleOCR  | 80+     | ⚡⚡⚡       | ⭐⭐⭐⭐     | 🆓    |
| EasyOCR          | OCR                          | https://github.com/JaidedAI/EasyOCR        | 80+     | ⚡⚡        | ⭐⭐⭐⭐     | 🆓    |
| Tesseract        | OCR                          | https://github.com/tesseract-ocr/tesseract | 100+    | ⚡⚡⚡       | ⭐⭐⭐      | 🆓    |
| DeepSeek OCR     | OCR                          | https://github.com/deepseek-ai             | Multi   | ⚡⚡        | ⭐⭐⭐⭐     | 🆓/💰 |
| Claude Vision    | Visão/LLM                    | https://www.anthropic.com                  | Multi   | ⚡         | ⭐⭐⭐⭐⭐    | 💰    |
| GPT‑4V           | Visão/LLM                    | https://platform.openai.com                | Multi   | ⚡         | ⭐⭐⭐⭐⭐    | 💰    |
| **Chandra**      | **Document Understanding**   | https://github.com/datalab-to/chandra      | Multi   | ⚡⚡        | ⭐⭐⭐⭐     | 🆓/💰 |

> **Nota**: Chandra pode atuar como *pós-processador* (consumindo o texto/boxes de um OCR) **ou** como pipeline completo de DU (OCR + layout + campos).

---

## 🧪 Instalação & Setup

```bash
# 1) Clone o repositório
git clone https://github.com/sua-org/ocr_project.git
cd ocr_project

# 2) Crie e ative o ambiente virtual
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows (PowerShell)
# .venv\Scripts\Activate.ps1

# 3) Atualize o pip e instale dependências
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Instalação dos OCR Engines

#### Dependências do sistema
- **Ubuntu/Debian**
  ```bash
  sudo apt update && sudo apt install -y tesseract-ocr libtesseract-dev poppler-utils
  ```
- **macOS (Homebrew)**
  ```bash
  brew install tesseract poppler
  ```
- **Windows**
  - Instale Tesseract (UB Mannheim builds). Após instalar, adicione o caminho do `tesseract.exe` ao `PATH` ou configure `TESSERACT_CMD` no `.env`.

#### PaddleOCR (CPU)
```bash
pip install "paddleocr>=2.7.0.3" "paddlepaddle>=2.5.0"
```

#### PaddleOCR (GPU) — opcional
Consulte a compatibilidade CUDA/cuDNN; instale `paddlepaddle-gpu` apropriado antes do `paddleocr`.

#### EasyOCR / Tesseract / DeepSeek OCR
```bash
pip install easyocr pytesseract
# DeepSeek OCR: ver instruções no repositório do projeto
```

### Variáveis de Ambiente

Crie um `.env` a partir do template:

```env
# Geral
APP_ENV=dev
DATA_DIR=./data
CACHE_DIR=./data/cache
OUTPUT_DIR=./data/outputs
MAX_WORKERS=4
ENABLE_ENGINES=paddle,easy,tesseract,deepseek,chandra

# Tesseract
TESSERACT_CMD=/usr/bin/tesseract

# LLMs
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
LLM_MODEL_OPENAI=gpt-4o-mini
LLM_MODEL_ANTHROPIC=claude-3-5-sonnet-202410

# Backend / DB (opcional)
DATABASE_URL=postgresql+psycopg2://user:pass@host:5432/db
JWT_SECRET=change-me

# Chandra (self-hosted ou endpoint externo)
CHANDRA_BASE_URL=http://localhost:9000
CHANDRA_API_KEY=
CHANDRA_MODE=auto        # auto|ocr_only|layout_only|keyvalue
```

Opcionalmente, um `config.yaml` pode detalhar parâmetros por engine:

```yaml
ocr:
  paddle:
    det_model: PP-OCRv4
    rec_model: PP-OCRv4
    lang: pt
    use_angle_cls: true
  easy:
    gpu: false
    lang_list: [pt, en, es]
  tesseract:
    psm: 3
    oem: 3
    lang: por+eng
  chandra:
    mode: auto         # auto|ocr_only|layout_only|keyvalue
    timeout: 60
processing:
  pdf:
    dpi: 300
    max_pages: 50
  image:
    denoise: true
    binarize: true
```

---

## ▶️ Como Executar

### Streamlit (UI)
```bash
bash scripts/run_streamlit.sh
# ou
streamlit run app/main.py
```

### FastAPI (Backend)
```bash
bash scripts/run_backend.sh
# ou
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

### Docker Compose
```bash
docker compose up --build -d
# UI em http://localhost:8501
# API em http://localhost:8000
```

### Linha de Comando (Quickstart)
```bash
python examples/quickstart.py \
  --file examples/sample_images/invoice.png \
  --engines paddle easy tesseract chandra \
  --output data/outputs/invoice_results.json
```

---

## 📐 Avaliação & Métricas

- **CER (Character Error Rate)** = *edit_distance(chars) / total_chars_ref*
- **WER (Word Error Rate)** = *(S + D + I) / N*, com substituições (S), deleções (D) e inserções (I).
- **Levenshtein** (caracter/word-level) — distância de edição.
- **Confiança média** — quando o engine provê *scores*.
- **Tempo/latência** por página e **throughput** (páginas/s).

**LLM Judge (opcional)**  
Compara semântica/estrutura do OCR com referência (ou *heurística de consistência* sem referência), gerando notas por critério:
- *Fidelidade Semântica*
- *Completude*
- *Formatação/Estrutura* (tabelas, campos, chaves/valores)
- *Robustez a ruído*

#### Benchmark reproduzível
```bash
python examples/benchmark_suite.py \
  --dataset examples/sample_pdfs \
  --engines paddle easy tesseract chandra \
  --metrics cer wer levenshtein \
  --report data/outputs/benchmark_report.csv
```

---

## 🔌 API (esboço rápido)

- `POST /ocr` — Executa OCR em arquivo enviado (multipart/form-data) ou URL.  
  **Body exemplo (JSON)** para Chandra via backend:
  ```json
  {
    "engine": "chandra",
    "file_url": "http://.../document.pdf",
    "options": {"mode": "auto"}
  }
  ```

- `POST /evaluate` — Avalia um ou mais resultados de OCR (heurísticas + LLM Judge).
- `GET /health` — Saúde do serviço.
- `GET /history` — (opcional) Lista histórico de execuções.

Veja `docs/API_REFERENCE.md` para contratos e exemplos.

---

## 🧩 Como adicionar um novo OCR

1. **Implementar o wrapper** em `src/ocr_engines.py` (classe/função `run_engine_xxx` com assinatura padronizada).
2. **Registrar o engine** em `src/config.py` (mapa `ENGINE_REGISTRY`).  
   - Para **Chandra**, use um *client* dedicado em `backend/services/chandra_service.py` e exponha em `ocr_service.py`.
3. **Expor no backend** via `backend/services/ocr_service.py`.
4. **Habilitar na UI** em `app/pages/settings.py` (checkbox/select).
5. **Criar testes** em `tests/test_ocr_engines.py` e adicionar no `benchmark_suite.py`.

---

## 🔗 Integração Chandra (Document Understanding)

**Quando usar:**  
- Precisa de **campos estruturados** (ex.: total, CNPJ, endereço).
- **Layout** (tabelas, boxes, key‑value) é determinante.
- **Pós‑processar** a saída de um OCR já existente.

**Fluxos suportados:**  
1) *OCR → Chandra* (pós‑processamento): usamos o OCR escolhido; passamos imagens/boxes para o Chandra enriquecer com estrutura.  
2) *Chandra end‑to‑end* (DU completo): o adapter envia PDF/imagens direto ao Chandra.

**Exemplo de uso no Python (cliente interno):**
```python
# backend/services/chandra_service.py (esboço)
import requests, os

BASE = os.getenv("CHANDRA_BASE_URL", "http://localhost:9000")
API_KEY = os.getenv("CHANDRA_API_KEY", "")
MODE = os.getenv("CHANDRA_MODE", "auto")

def chandra_extract(file_bytes: bytes, filename: str, mode: str = None):
    mode = mode or MODE
    headers = {"Authorization": f"Bearer {API_KEY}"} if API_KEY else {}
    files = {"file": (filename, file_bytes)}
    data = {"mode": mode}
    r = requests.post(f"{BASE}/v1/extract", headers=headers, files=files, data=data, timeout=60)
    r.raise_for_status()
    return r.json()  # retorna layout, campos, tabelas, texto
```

**UI:**  
- `Settings → Engines`: habilite **Chandra** e escolha `mode` (*auto/ocr_only/layout_only/keyvalue*).  
- Em `Compare`, uma aba extra mostra **campos e tabelas** detectados.

**Métricas extras (DU):**  
- *Field Accuracy / F1 por campo*, *Table cell accuracy*, *Key-value match rate*.

---

## 🔒 Boas Práticas de Dados & Segurança

- **PII/PHI**: evite enviar dados sensíveis a provedores externos sem base legal/consentimento.
- **Criptografia**: armazene chaves no `.env`; não comite segredos.
- **Retenção**: configure `CACHE_DIR` e políticas de limpeza (vide `scripts/cleanup.sh`).
- **Auditoria**: habilite `logs/` e, se usar DB, persistência de metadados de execução.

---

## 🤝 Contribuição

1. Crie uma *issue* descrevendo a proposta.
2. Abra um *fork* e uma *feature branch*.
3. Garanta *lint* e *tests* verdes:
   ```bash
   flake8 && black . && pytest -q
   ```
4. Abra um PR com descrição clara, *checklist* e exemplos.

---

## ❓ FAQ & Troubleshooting

- **`pytesseract.pytesseract.TesseractNotFoundError`**  
  Configure `TESSERACT_CMD` no `.env` com o caminho do binário.

- **`pdf2image` não encontra `pdftoppm`**  
  Instale o **Poppler** (`apt install poppler-utils` ou `brew install poppler`).

- **Baixa qualidade em PDFs escaneados**  
  Tente `dpi=300/400/600`, habilite *binarize* e *denoise* em `image_processor.py`.

- **Lentidão ao processar muitos arquivos**  
  Ajuste `MAX_WORKERS`, use cache e prefira PNG monócromo quando possível.

- **GPU (PaddleOCR)**  
  Verifique versão correta de `paddlepaddle-gpu` compatível com sua CUDA.

- **Chandra retorna 401/404/timeout**  
  Verifique `CHANDRA_BASE_URL`, `CHANDRA_API_KEY` e `CHANDRA_MODE`; confira logs do serviço e políticas de CORS/autenticação.

---

## 📜 Licença & Agradecimentos

Distribuído sob licença **MIT**.  
Agradecimentos às comunidades **PaddleOCR**, **EasyOCR**, **Tesseract**, **DeepSeek**, **Anthropic/Claude**, **OpenAI** e **Chandra** (datalab‑to).
