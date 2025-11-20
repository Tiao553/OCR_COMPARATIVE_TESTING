# 01 – Visão de Arquitetura

![Arquitetura alto_nivel](diagrams/ocr_evaluation_platform.svg)

## Componentes Principais

### 1. Frontend – Streamlit (`app/`)

- Páginas:
  - `home.py`: visão geral e atalho para rodar testes.
  - `compare.py`: upload, seleção de engines, visualização e comparação.
  - `history.py`: histórico de execuções (futuro).
  - `settings.py`: seleção de engines, chave de LLM, opções do Chandra, etc.
- Componentes reutilizáveis (`components/`):
  - `file_uploader.py`, `ocr_processor.py`, `results_display.py`, `metrics.py`.
- Estática/estilo em `assets/`.

### 2. Backend – FastAPI (`backend/`)

- Rotas (`routes/`):
  - `ocr_routes.py`: `POST /ocr`.
  - `evaluation_routes.py`: `POST /evaluate`.
  - `health_routes.py`: `GET /health`.
- Serviços (`services/`):
  - `ocr_service.py`: orquestra os engines de OCR.
  - `evaluation_service.py`: métricas, heurísticas, LLM Judge e Chandra.
  - `cache_service.py`: cache de resultados.
  - `chandra_service.py`: adapter/cliente para o Chandra.
- Core:
  - `evaluator.py`, `llm_judge.py`, `heuristics.py`, `models.py`, `database.py`.
- Cross-cutting:
  - `middleware/logging.py`, `middleware/auth.py` (opcional).

### 3. Núcleo de OCR

Engines suportados:

- PaddleOCR, EasyOCR, Tesseract, DeepSeek OCR.
- Vision/LLM: Claude Vision, GPT-4V.
- Chandra para *document understanding*.

Todas são encapsuladas por uma camada de serviço (`ocr_service`) que expõe
uma interface única para o resto do backend.

## Fluxo de Alto Nível

1. Usuário faz upload de PDF/imagem pela UI (Streamlit).
2. A UI chama o backend (`POST /ocr`) com o arquivo e lista de engines.
3. O backend:
   - Verifica cache/histórico.
   - Executa engines via `ocr_service`.
   - Persiste resultados.
4. Opcionalmente, a UI dispara `POST /evaluate` para aplicar:
   - Métricas clássicas.
   - Heurísticas de consistência.
   - LLM Judge.
   - Integração com Chandra.
5. Os resultados são retornados para a UI, que:
   - Exibe textos lado a lado.
   - Mostra métricas e scores.
   - Oferece download de relatórios (JSON/CSV/…).

O diagrama detalhado está em `docs/diagrams/ocr_evaluation_platform.svg`
e referenciado no README.

