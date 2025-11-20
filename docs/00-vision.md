# 00 – Visão do Projeto

## 1. Nome e Descrição Curta

**Nome de trabalho:** OCR Comparative Testing Project  
**Tagline:** _“Um laboratório unificado para testar, comparar e entender OCR em documentos reais.”_

Este projeto implementa uma **plataforma integrada** para teste, comparação e avaliação de múltiplos sistemas de OCR, combinando:

- UI interativa em **Streamlit**
- Backend robusto em **FastAPI**
- Engines clássicas de OCR (PaddleOCR, EasyOCR, Tesseract, DeepSeek OCR)
- Integrações com **Vision/LLM** e **Chandra** para *Document Understanding*

---

## 2. Problema que o Projeto Resolve

Equipes que trabalham com documentos escaneados esbarram em problemas recorrentes:

- Testes de OCR são feitos com **scripts soltos**, sem padronização.
- É difícil comparar **custo × qualidade × latência** entre engines.
- Não há centralização de **resultados, parâmetros e histórico de experimentos**.
- A avaliação é focada só em texto, sem levar em conta:
  - **Layout** (tabelas, boxes, colunas)
  - **Campos estruturados** (ex.: CNPJ, total, datas)
  - **Casos de uso específicos** (boletos, NFs, contratos, formulários, etc.)

O resultado: muita tentativa e erro, retrabalho e pouca rastreabilidade.

> **Resumo do problema:** falta um **laboratório padronizado** para comparar OCRs (e DU) de forma prática, visual e reproduzível.

---

## 3. Visão e Objetivos

### 3.1 Visão

Criar um **laboratório de OCR e Document Understanding** que:

- Seja simples o bastante para testes rápidos de produto;
- Seja flexível o bastante para pesquisas e benchmarks mais sérios;
- Sirva como **base de arquitetura** para soluções de OCR em produção.

### 3.2 Objetivos Principais

1. **Comparação justa de engines de OCR**  
   - Rodar múltiplos engines em um mesmo documento, com os mesmos parâmetros de pipeline.

2. **Avaliação quantitativa e qualitativa**  
   - Métricas clássicas (CER, WER, Levenshtein, tempo, throughput).  
   - Avaliação semântica/estrutural via **LLM Judge**.  
   - Uso de **Chandra** para entender layout, tabelas e campos.

3. **Reprodutibilidade e histórico**  
   - Cada execução é um “experimento” com:
     - Documento(s) usados
     - Engines selecionadas
     - Parâmetros e configs
     - Resultados e métricas
   - Possibilidade de reabrir e comparar experimentos ao longo do tempo.

4. **Extensibilidade**  
   - Facilidade para adicionar:
     - Novos engines de OCR
     - Novas métricas
     - Novos modos de integração com LLMs e DU (como Chandra).

---

## 4. Personas e Casos de Uso

### 4.1 Personas

| Persona           | Perfil                                                                                      | O que busca                                                                                 |
|-------------------|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| **Engenheiro(a) de Dados / MLOps** | Mantém pipelines de documentos em produção                                       | Medir impacto de trocar engine/configuração; entender custo, latência e falhas              |
| **Cientista de Dados / Pesquisador(a)** | Faz experimentos de modelos/engines                                             | Rodar benchmarks controlados, exportar relatórios e repetir experimentos                    |
| **PM / PO de Produto**    | Focado(a) no resultado de negócio (ex.: leitura correta de NFs, boletos)           | Visualizar lado a lado, entender trade-offs, justificar decisões de tecnologia              |
| **Time de Operação / Backoffice** | Conhece bem os documentos do dia a dia (boletos, contratos, laudos etc.)     | Validar se a leitura está “suficiente” para operação, apontar erros práticos               |

### 4.2 Casos de Uso Típicos

- **Comparar OCR para um tipo de documento**  
  Ex.: “Qual engine lê melhor notas fiscais escaneadas em preto e branco?”

- **Avaliar robustez**  
  Ex.: “Como cada engine se comporta em PDFs com baixa resolução ou fotos tortas?”

- **Avaliar Document Understanding**  
  Ex.: “Qual combinação OCR + Chandra extrai melhor os campos `total`, `CNPJ`, `vencimento`?”

- **Analisar custo vs qualidade**  
  Ex.: “Vale pagar por GPT-4V/Claude Vision ou PaddleOCR + Chandra já atende?”

---

## 5. Escopo do MVP (Versão 1)

### 5.1 Funcionalidades Incluídas

- **UI (Streamlit)**
  - Upload de PDFs/imagens.
  - Seleção de engines de OCR a serem testadas.
  - Execução de um “experimento” por vez.
  - Visualização lado a lado dos textos extraídos.
  - Exibição de métricas básicas.

- **Backend (FastAPI)**
  - Rotas:
    - `POST /ocr` – roda os engines selecionados.
    - `POST /evaluate` – aplica métricas/heurísticas (mesmo que numa primeira versão simples).
    - `GET /health` – saúde do serviço.
  - Integração inicial com:
    - PaddleOCR, EasyOCR, Tesseract, DeepSeek OCR.
    - Chandra em modo simples (ex.: apenas um endpoint de extração).
  - Persistência mínima de:
    - ID de experimento.
    - Engine(s) utilizadas.
    - Resultados de OCR e avaliação.

- **Métricas**
  - CER, WER, distância de Levenshtein.
  - Tempo de execução (por engine, por página).

### 5.2 Fora de Escopo do MVP (para futura evolução)

- Multiusuário com permissões avançadas.
- Painéis complexos de BI/dashboards embutidos.
- Orquestração distribuída (fila, múltiplos workers).
- Gestão de datasets rotulados em larga escala.
- Versão “enterprise” com SSO, auditoria formal etc.

---

## 6. Métricas de Sucesso

Como saber se o projeto cumpriu seu papel?

- **Velocidade de experimento**  
  - Setup rápido: novo usuário consegue rodar um benchmark inicial em poucos minutos.
  - Comparar 3+ engines em um mesmo documento com poucos cliques.

- **Adoção interna (ou pessoal)**
  - É usado como ferramenta padrão para avaliar novas engines/configs de OCR.
  - É reutilizado como “padrão arquitetural” em outros projetos com OCR.

- **Qualidade da decisão**
  - Ajuda a responder com clareza:
    - “Qual engine/config é melhor para este tipo de documento?”
    - “Vale usar DU avançado (Chandra/LLM) ou OCR simples resolve?”

---

## 7. Requisitos Não Funcionais

- **Modularidade**
  - Engines de OCR e métodos de avaliação devem ser plugáveis, via registros/config.

- **Observabilidade**
  - Logging mínimo:
    - Tempo por engine.
    - Erros de engine/serviço externo.
    - Estatísticas básicas de uso.

- **Reprodutibilidade**
  - Capacidade de reexecutar experimentos com os mesmos parâmetros.
  - Identificador único para cada experimento.

- **Configurabilidade**
  - Engines, timeouts, modelos de LLM, modos de Chandra configuráveis via `.env`/`config.yaml`/UI.

- **Portabilidade**
  - Deve funcionar em ambiente local (dev) com poucos comandos:
    - `python -m venv`, `pip install -r requirements.txt`, `streamlit run`, `uvicorn`.
  - Opcionalmente, `docker compose up`.

---

## 8. Riscos, Limitações e Hipóteses

- **Qualidade do dataset**  
  - A plataforma não “garante” a qualidade do dataset de teste: isso é responsabilidade do usuário.

- **Limites de serviços externos**
  - Chandra, GPT-4V, Claude Vision e outros podem ter:
    - Limites de uso, custo e latência instáveis.
  - A plataforma precisa tratar falhas com graça (timeouts, 429, 5xx).

- **Hardware**
  - Alguns engines podem exigir GPU para performance adequada.
  - O MVP assume, inicialmente, execução em CPU, com performance “aceitável” para testes.

---

## 9. Relação com o Roadmap

Este documento é o “porquê” do projeto.  
O **“como”** será detalhado em:

- `docs/01-architecture-overview.md` – visão técnica da arquitetura.
- Seções de **Roadmap & Fases** no `README.md` – planejamento da implementação.
