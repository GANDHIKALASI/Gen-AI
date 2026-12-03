# 📋 180-Day GenAI Syllabus & Project Plan

> Complete curriculum covering **19 Sections** and **15 Hands-On Projects** (`03 Dec 2026` → `31 May 2027`).
>
> *Note: In the daily schedule, Section 18 (Model Context Protocol) is placed at Days 141–151 right after Section 15 (Observability) so it connects directly with Agentic AI. Below, all 19 sections and 15 projects are listed in syllabus order.*

---

## 🛠️ 15 Hands-On Projects (In Order)

| # | Project | Section | Days | Dates |
| :---: | :--- | :--- | :---: | :--- |
| **Project 01** | Chatbot with LangChain | 5. LangChain | 40–42 | 11 Jan 2027 – 13 Jan 2027 |
| **Project 02** | Voice-Based AI Assistant | 6. Voice GenAI | 49–51 | 20 Jan 2027 – 22 Jan 2027 |
| **Project 03** | AI Image Generation & Understanding App | 7. Computer Vision AI | 58–60 | 29 Jan 2027 – 31 Jan 2027 |
| **Project 04** | NLP App for Sentiment Analysis & Text Classification | 8. NLP | 68–69 | 08 Feb 2027 – 09 Feb 2027 |
| **Project 05** | Semantic Search App Using Embeddings | 9. Embeddings | 75–76 | 15 Feb 2027 – 16 Feb 2027 |
| **Project 06** | Semantic Search App Using a Vector Database | 10. Vector Databases | 85–86 | 25 Feb 2027 – 26 Feb 2027 |
| **Project 07** | PDF Question-Answering RAG App | 11. RAG | 96–98 | 08 Mar 2027 – 10 Mar 2027 |
| **Project 08** | GenAI project using AWS Bedrock | 12. AWS GenAI Services | 104–106 | 16 Mar 2027 – 18 Mar 2027 |
| **Project 09** | Web Research Agent with MCP | 13. Agentic AI | 117–119 | 29 Mar 2027 – 31 Mar 2027 |
| **Project 10** | Compare Multiple LLMs Using the Same Evaluation Dataset | 14. LLM Evaluation | 129–130 | 10 Apr 2027 – 11 Apr 2027 |
| **Project 11** | Dashboard for Latency, Token Usage, Errors & Cost | 15. LLM Observability | 139–140 | 20 Apr 2027 – 21 Apr 2027 |
| **Project 12** | Secure an LLM App Against Prompt Injection & Data Leakage | 16. GenAI Security & Guardrails | 161–162 | 12 May 2027 – 13 May 2027 |
| **Project 13** | GenAI Cost Dashboard & Reduce Cost Without Sacrificing Quality | 17. GenAI Cost Optimization | 173–174 | 24 May 2027 – 25 May 2027 |
| **Project 14** | MCP Server for a Custom REST API | 18. Model Context Protocol (MCP) | 150–151 | 01 May 2027 – 02 May 2027 |
| **Project 15** | Deploy a GenAI Project on Production | 19. Deployment | 179–180 | 30 May 2027 – 31 May 2027 |

---

## 📚 All 19 Syllabus Sections (In Order)

### 1. Intro to GenAI *(Days 1–7 • 7 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-01](./Day-01/) | 03 Dec 2026 | Course intro + learning roadmap — how this 180-day plan works + History of AI — key milestones to LLMs | Set up notes folder + Colab account + Make a 10-point timeline |
| [Day-02](./Day-02/) | 04 Dec 2026 | AI vs ML vs Deep Learning vs Generative AI | Write 1-line definitions + 1 example each |
| [Day-03](./Day-03/) | 05 Dec 2026 | Real-world GenAI use cases | List 10 use cases, pick 3 for your career |
| [Day-04](./Day-04/) | 06 Dec 2026 | Introduction to LLMs + types of LLMs | Compare open vs closed, general vs specialised |
| [Day-05](./Day-05/) | 07 Dec 2026 | LLM families: GPT, Claude, Gemini | Compare strengths, pricing, context in a table |
| [Day-06](./Day-06/) | 08 Dec 2026 | LLM families: Llama, Mistral, Qwen, Phi, Grok | Note open-weight vs API-only + best use each |
| [Day-07](./Day-07/) | 09 Dec 2026 | Google Colab + LLM SDKs; first LLM API call | Run your first API call in Colab |

### 2. LLM Deep Dive *(Days 8–15 • 8 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-08](./Day-08/) | 10 Dec 2026 | What is a language model? How ChatGPT-like apps work + Next-token prediction + tokens & tokenization | Sketch the app flow: UI -> API -> model -> reply + Tokenise 5 sentences; count tokens with a tokenizer |
| [Day-09](./Day-09/) | 11 Dec 2026 | Vocabulary in LLMs + embeddings — intuition & examples + Context window & context length | Find nearest words for 5 sample words + Test what breaks when context overflows |
| [Day-10](./Day-10/) | 12 Dec 2026 | Transformer architecture — high-level overview | Draw the encoder/decoder block diagram |
| [Day-11](./Day-11/) | 13 Dec 2026 | Attention mechanism — intuition | Explain attention in plain words, with an example |
| [Day-12](./Day-12/) | 14 Dec 2026 | Model parameters, weights & biases | Explain params vs weights with a tiny example |
| [Day-13](./Day-13/) | 15 Dec 2026 | Pre-training + fine-tuning | List when to pre-train, fine-tune, or just prompt |
| [Day-14](./Day-14/) | 16 Dec 2026 | Inference — how an LLM generates a response, step by step | Trace one prompt through generation |
| [Day-15](./Day-15/) | 17 Dec 2026 | Temperature, Top-K, Top-P, max output tokens, deterministic vs non-deterministic | Experiment: same prompt, 3 temperatures, compare |

### 3. Prompt Engineering *(Days 16–21 • 6 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-16](./Day-16/) | 18 Dec 2026 | What is prompt engineering? How LLMs interpret prompts + Zero-shot, one-shot, few-shot prompting | Rewrite 3 bad prompts into good ones + Test all three on the same task, compare |
| [Day-17](./Day-17/) | 19 Dec 2026 | Role / persona prompting + system vs user vs assistant messages + Instruction prompting + providing context & relevant information | Build a persona prompt with clear system message + Add context to a prompt; measure improvement |
| [Day-18](./Day-18/) | 20 Dec 2026 | Structured prompting: XML & JSON, output formatting & format constraints | Force JSON output and validate it in code |
| [Day-19](./Day-19/) | 21 Dec 2026 | Prompt templates, dynamic variables + prompt chaining | Build a reusable template + a 2-step chain |
| [Day-20](./Day-20/) | 22 Dec 2026 | Chain-of-Thought + reasoning prompts; context engineering; evaluating prompt quality | Compare CoT vs direct answer on 3 reasoning tasks |
| [Day-21](./Day-21/) | 23 Dec 2026 | Prompt injection, jailbreaking, security & defensive strategies | Try 3 injection attempts on your own app; then defend it |

### 4. Python, FastAPI & Streamlit *(Days 22–33 • 12 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-22](./Day-22/) | 24 Dec 2026 | Python for GenAI — env setup, virtual environments + Python refresher: variables, types, conditions, loops | Create a venv + requirements.txt for this course + Solve 5 quick exercises |
| [Day-23](./Day-23/) | 25 Dec 2026 | Functions, modules, packages + lists, dicts, tuples, sets + Object-oriented Python + exception handling | Refactor a script into modules + Build a small class with error handling |
| [Day-24](./Day-24/) | 26 Dec 2026 | Working with JSON + Python type hints + Introduction to async/await | Parse and validate a JSON API response + Convert a sync API call to async |
| [Day-25](./Day-25/) | 27 Dec 2026 | Introduction to FastAPI + building REST APIs | Build a GET + POST API |
| [Day-26](./Day-26/) | 28 Dec 2026 | Request, path & query parameters | Add all three parameter types to your API |
| [Day-27](./Day-27/) | 29 Dec 2026 | Request & response models with Pydantic | Add Pydantic models + validation errors |
| [Day-28](./Day-28/) | 30 Dec 2026 | Async endpoints in FastAPI | Make your endpoints async; test with concurrent calls |
| [Day-29](./Day-29/) | 31 Dec 2026 | Environment variables & API key management | Move keys to .env; never hard-code them |
| [Day-30](./Day-30/) | 01 Jan 2027 | Error handling & HTTP status codes | Add proper errors + status codes to your API |
| [Day-31](./Day-31/) | 02 Jan 2027 | Introduction to Streamlit + project setup; components (text, buttons, inputs, select) | Build a Streamlit page with inputs + a button |
| [Day-32](./Day-32/) | 03 Jan 2027 | Displaying text, images, tables & JSON in Streamlit | Build a results page for an LLM call |
| [Day-33](./Day-33/) | 04 Jan 2027 | Session state, forms, callbacks & file uploads in Streamlit | Build a chat UI with history + file upload |

### 5. LangChain *(Days 34–42 • 9 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-34](./Day-34/) | 05 Jan 2027 | Introduction to LangChain & its architecture + Chat models & LLM integration | Map LangChain components to your chatbot + Swap 2 models behind the same chain |
| [Day-35](./Day-35/) | 06 Jan 2027 | Prompt templates & chat prompt templates + Message handling: system, human, AI, tool messages | Build a chat prompt template + Build a conversation with typed messages |
| [Day-36](./Day-36/) | 07 Jan 2027 | Structured output & output parsers (JSON, Zod-style) | Parse LLM output into a validated object |
| [Day-37](./Day-37/) | 08 Jan 2027 | LCEL — LangChain Expression Language | Build a chain with LCEL pipes |
| [Day-38](./Day-38/) | 09 Jan 2027 | Runnables: Sequence, Parallel, Lambda, Branch | Build one chain using each Runnable type |
| [Day-39](./Day-39/) | 10 Jan 2027 | Chains: Sequential, Parallel, Conditional | Build a conditional chain that routes by intent |
| [Day-40](./Day-40/) | 11 Jan 2027 | PROJECT 1 — Chatbot with LangChain (Day 1 of 3) | Scaffold chatbot: UI + chain + memory |
| [Day-41](./Day-41/) | 12 Jan 2027 | PROJECT 1 — Chatbot with LangChain (Day 2 of 3) | Add tools / retrieval + structured output |
| [Day-42](./Day-42/) | 13 Jan 2027 | PROJECT 1 — Chatbot with LangChain (Day 3 of 3) | Polish, test 10 prompts, write README |

### 6. Voice GenAI *(Days 43–51 • 9 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-43](./Day-43/) | 14 Jan 2027 | Introduction to Voice AI & speech technologies; how voice AI systems work + Text-to-Speech (TTS) + Speech-to-Text / ASR | Draw STT -> LLM -> TTS pipeline + Run TTS and STT on the same sentence |
| [Day-44](./Day-44/) | 15 Jan 2027 | Audio input/output & formats; working with speech recognition models + Working with TTS models + OpenAI audio models & APIs | Record audio, convert format, transcribe it + Build a TTS call with voice + speed settings |
| [Day-45](./Day-45/) | 16 Jan 2027 | Open-source speech models + speech translation & multilingual voice AI | Compare an open-source STT model on Hindi/English |
| [Day-46](./Day-46/) | 17 Jan 2027 | Voice cloning — concepts, use cases & ethics | Write the ethics + consent rules for cloning |
| [Day-47](./Day-47/) | 18 Jan 2027 | Speaker identification & diarization + Voice Activity Detection (VAD) | Diarise a 2-speaker clip; add VAD |
| [Day-48](./Day-48/) | 19 Jan 2027 | Real-time voice AI, streaming audio, latency & performance | Measure latency of STT -> LLM -> TTS |
| [Day-49](./Day-49/) | 20 Jan 2027 | PROJECT 2 — Voice-Based AI Assistant (Day 1 of 3) | Build STT -> LLM -> TTS pipeline |
| [Day-50](./Day-50/) | 21 Jan 2027 | PROJECT 2 — Voice-Based AI Assistant (Day 2 of 3) | Add streaming, interruption + multilingual support |
| [Day-51](./Day-51/) | 22 Jan 2027 | PROJECT 2 — Voice-Based AI Assistant (Day 3 of 3) | Test 10 voice prompts, fix latency, write README |

### 7. Computer Vision AI *(Days 52–60 • 9 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-52](./Day-52/) | 23 Jan 2027 | Introduction to Computer Vision; traditional vs generative vision AI + How image generation works; text-to-image + image-to-image | List 5 tasks for each approach + Generate 5 images from prompts; vary one word |
| [Day-53](./Day-53/) | 24 Jan 2027 | Diffusion models — intuition; latent diffusion; Stable Diffusion + Hosted image generation APIs; editing, inpainting & outpainting | Explain diffusion in plain words with a diagram + Edit an image with inpainting via API |
| [Day-54](./Day-54/) | 25 Jan 2027 | Image-to-video & text-to-video generation | Generate a short clip from text + from an image |
| [Day-55](./Day-55/) | 26 Jan 2027 | Image understanding with multimodal LLMs; VQA; captioning & summarisation | Ask 10 questions about one image |
| [Day-56](./Day-56/) | 27 Jan 2027 | OCR & document understanding; vision-language models (VLMs) | Extract text from a document image with OCR + VLM |
| [Day-57](./Day-57/) | 28 Jan 2027 | Multimodal models: text, images & video; evaluating image quality & limitations | Compare 2 models on the same image task |
| [Day-58](./Day-58/) | 29 Jan 2027 | PROJECT 3 — AI Image Generation & Understanding App (Day 1 of 3) | Scaffold app: generate + describe images |
| [Day-59](./Day-59/) | 30 Jan 2027 | PROJECT 3 — AI Image Generation & Understanding App (Day 2 of 3) | Add editing, VQA + captioning |
| [Day-60](./Day-60/) | 31 Jan 2027 | PROJECT 3 — AI Image Generation & Understanding App (Day 3 of 3) | Test, fix, write README + demo screenshots |

### 8. NLP *(Days 61–69 • 9 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-61](./Day-61/) | 01 Feb 2027 | Introduction to NLP & real-world use cases; NLP vs NLU vs NLG + Text preprocessing & cleaning; tokenization (word, sentence, subword) | Map 10 products to NLP/NLU/NLG + Clean + tokenise 5 messy texts |
| [Day-62](./Day-62/) | 02 Feb 2027 | Stemming & lemmatization; stop words & punctuation removal + POS tagging + Named Entity Recognition (NER) | Compare stemming vs lemmatization output + Tag + extract entities from a news article |
| [Day-63](./Day-63/) | 03 Feb 2027 | N-grams & text representation; Bag of Words; TF-IDF | Build BoW + TF-IDF on a small corpus |
| [Day-64](./Day-64/) | 04 Feb 2027 | Word embeddings: Word2Vec, GloVe, FastText | Find similar words with pre-trained embeddings |
| [Day-65](./Day-65/) | 05 Feb 2027 | Text classification + sentiment analysis + spam detection | Train a simple classifier on labelled data |
| [Day-66](./Day-66/) | 06 Feb 2027 | Text similarity, topic modelling (LDA), summarisation, machine translation | Summarise + find similar docs in a set |
| [Day-67](./Day-67/) | 07 Feb 2027 | Using spaCy & NLTK for NLP | Rebuild one earlier task with spaCy |
| [Day-68](./Day-68/) | 08 Feb 2027 | PROJECT 4 — NLP App for Sentiment Analysis & Text Classification (Day 1 of 2) | Scaffold app + classifier |
| [Day-69](./Day-69/) | 09 Feb 2027 | PROJECT 4 — NLP App for Sentiment Analysis & Text Classification (Day 2 of 2) | Test on 20 texts, add UI, write README |

### 9. Embeddings *(Days 70–76 • 7 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-70](./Day-70/) | 10 Feb 2027 | Introduction to embeddings; why we need them + Words, sentences, documents & image embeddings | Explain embeddings to a non-technical friend + Generate all four types for one example |
| [Day-71](./Day-71/) | 11 Feb 2027 | One-hot vs dense embeddings; high-dimensional vectors & dimensions + Semantic vs keyword similarity; cosine similarity, Euclidean distance, dot product | Compare one-hot vs dense on a tiny vocab + Compute all three for 5 sentence pairs |
| [Day-72](./Day-72/) | 12 Feb 2027 | Word embeddings + contextual embeddings; sentence & document embeddings | Compare static vs contextual embeddings |
| [Day-73](./Day-73/) | 13 Feb 2027 | Embedding models; generating embeddings via API; choosing a model | Compare 2 embedding models on the same data |
| [Day-74](./Day-74/) | 14 Feb 2027 | Chunking before embeddings; dimensions, normalisation & performance | Chunk one long doc 3 ways; compare retrieval |
| [Day-75](./Day-75/) | 15 Feb 2027 | PROJECT 5 — Semantic Search App Using Embeddings (Day 1 of 2) | Build embed + search over a small corpus |
| [Day-76](./Day-76/) | 16 Feb 2027 | PROJECT 5 — Semantic Search App Using Embeddings (Day 2 of 2) | Add UI, test 10 queries, write README |

### 10. Vector Databases *(Days 77–86 • 10 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-77](./Day-77/) | 17 Feb 2027 | Introduction to vector databases; why we need them + Vector DB vs vector index; how vector DBs store embeddings | Compare traditional DB vs vector DB in a table + Explain storage + index in plain words |
| [Day-78](./Day-78/) | 18 Feb 2027 | Vector similarity search; exact vs ANN search + Indexing: HNSW & IVF; distance metrics (cosine, Euclidean, dot) | Test exact vs ANN speed/accuracy + Compare HNSW vs IVF on your data |
| [Day-79](./Day-79/) | 19 Feb 2027 | Metadata storage & filtering; CRUD — insert, update, delete vectors | Build CRUD + filtered search |
| [Day-80](./Day-80/) | 20 Feb 2027 | Top-K similarity search + hybrid search (keyword + vector) | Add hybrid search; compare with pure vector |
| [Day-81](./Day-81/) | 21 Feb 2027 | Popular vector DBs: FAISS, Chroma, Qdrant, Pinecone, Weaviate, Milvus | Compare 3 in a table: local vs cloud, cost, ease |
| [Day-82](./Day-82/) | 22 Feb 2027 | Local vs cloud-hosted vector DBs; connecting an embedding model | Connect your embedding model to Chroma/Qdrant |
| [Day-83](./Day-83/) | 23 Feb 2027 | Document chunking & metadata design; persistence, collections & namespaces | Design a collection schema for PDFs |
| [Day-84](./Day-84/) | 24 Feb 2027 | Vector search performance, index tuning; Precision@K & Recall@K | Measure Precision@K / Recall@K on 20 queries |
| [Day-85](./Day-85/) | 25 Feb 2027 | PROJECT 6 — Semantic Search App Using a Vector Database (Day 1 of 2) | Build search app on a vector DB |
| [Day-86](./Day-86/) | 26 Feb 2027 | PROJECT 6 — Semantic Search App Using a Vector Database (Day 2 of 2) | Test, tune Top-K, write README |

### 11. RAG *(Days 87–98 • 12 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-87](./Day-87/) | 27 Feb 2027 | Introduction to RAG; why we need it; LLM limits & how RAG helps + RAG architecture & workflow; RAG vs fine-tuning vs prompt engineering | List 5 LLM limits RAG fixes + Draw the full RAG pipeline |
| [Day-88](./Day-88/) | 28 Feb 2027 | RAG pipeline: ingestion, indexing, retrieval, generation + Document loaders & parsing: PDF, DOCX, TXT, CSV, web pages | Build a minimal end-to-end RAG + Load 5 file types into one pipeline |
| [Day-89](./Day-89/) | 01 Mar 2027 | Text chunking: fixed-size vs recursive; semantic & structure-aware chunking + Generating embeddings + storing in a vector DB; query processing & embeddings | Compare 3 chunking strategies on one PDF + Wire embeddings -> vector DB -> query |
| [Day-90](./Day-90/) | 02 Mar 2027 | Similarity search & Top-K retrieval; metadata filtering & access control + Building context for prompts; grounded answers; citations & source attribution | Add metadata filters + access rules + Add citations to every answer |
| [Day-91](./Day-91/) | 03 Mar 2027 | Conversational RAG & chat history; query rewriting & multi-query retrieval + Hybrid search + reranking retrieved documents | Add history + query rewriting + Add hybrid search + a reranker; measure gain |
| [Day-92](./Day-92/) | 04 Mar 2027 | Types of RAG: Agentic, Corrective, Self-RAG, Adaptive, Long-Context, Multi-Document | Compare the types in a table with use cases |
| [Day-93](./Day-93/) | 05 Mar 2027 | Advanced retrieval: parent-child & contextual retrieval; no-result, hallucination & irrelevant context | Handle no-result + irrelevant context gracefully |
| [Day-94](./Day-94/) | 06 Mar 2027 | RAG evaluation: context precision/recall, faithfulness, answer relevance; observability, latency & cost | Evaluate your RAG on 10 questions |
| [Day-95](./Day-95/) | 07 Mar 2027 | RAG security: prompt injection, data leakage & access control | Test injection + leakage on your RAG |
| [Day-96](./Day-96/) | 08 Mar 2027 | PROJECT 7 — PDF Question-Answering RAG App (Day 1 of 3) | Scaffold PDF RAG with citations |
| [Day-97](./Day-97/) | 09 Mar 2027 | PROJECT 7 — PDF Question-Answering RAG App (Day 2 of 3) | Add conversational RAG + reranking |
| [Day-98](./Day-98/) | 10 Mar 2027 | PROJECT 7 — PDF Question-Answering RAG App (Day 3 of 3) | Evaluate, fix, write README + demo |

### 12. AWS GenAI Services *(Days 99–106 • 8 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-99](./Day-99/) | 11 Mar 2027 | Amazon intro: S3 + EC2 + CloudFront + Amazon Bedrock — models, access & first call | Set up an S3 bucket + a static front-end + Make your first Bedrock call |
| [Day-100](./Day-100/) | 12 Mar 2027 | Amazon SageMaker AI + Bedrock Knowledge Bases + Titan Embeddings | Note when SageMaker fits vs Bedrock + Build a Knowledge Base over your docs |
| [Day-101](./Day-101/) | 13 Mar 2027 | Bedrock Agents / AgentCore + Bedrock Flows | Build a simple Bedrock Agent flow |
| [Day-102](./Day-102/) | 14 Mar 2027 | Bedrock Guardrails + Model Evaluation | Add guardrails; run a model evaluation |
| [Day-103](./Day-103/) | 15 Mar 2027 | Amazon Nova + Transcribe, Polly, Rekognition, Textract | Try one call from each service |
| [Day-104](./Day-104/) | 16 Mar 2027 | PROJECT 8 — GenAI project using AWS Bedrock (Day 1 of 3) | Scaffold Bedrock app (RAG or chatbot) |
| [Day-105](./Day-105/) | 17 Mar 2027 | PROJECT 8 — GenAI project using AWS Bedrock (Day 2 of 3) | Add Knowledge Base + guardrails |
| [Day-106](./Day-106/) | 18 Mar 2027 | PROJECT 8 — GenAI project using AWS Bedrock (Day 3 of 3) | Deploy, test, note costs, write README |

### 13. Agentic AI *(Days 107–119 • 13 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-107](./Day-107/) | 19 Mar 2027 | Introduction to AI agents; chatbots vs agents vs traditional workflows + Agent architecture & core components; how agents work — reasoning, planning, action | Compare the three with examples + Draw an agent loop diagram |
| [Day-108](./Day-108/) | 20 Mar 2027 | Tools & tool calling; function calling & structured tool arguments + Defining tools & schemas; connecting LLMs to external APIs | Define 3 tools with schemas + Connect an LLM to a real external API |
| [Day-109](./Day-109/) | 21 Mar 2027 | Agent state & context; short-term & long-term memory + Planning & task decomposition; ReAct pattern | Add short + long-term memory to an agent + Build a ReAct agent on a multi-step task |
| [Day-110](./Day-110/) | 22 Mar 2027 | Tool selection & execution; multi-step workflows + Human-in-the-loop & approval workflows | Trace tool choices on 3 tasks + Add an approval step before a high-impact action |
| [Day-111](./Day-111/) | 23 Mar 2027 | Error handling, retries & recovery; agent loops, stopping conditions & iteration limits + Single-agent vs multi-agent systems; communication & coordination | Add retries + a max-iteration guard + Compare single vs multi-agent designs |
| [Day-112](./Day-112/) | 24 Mar 2027 | Handoffs & delegation between agents | Build a 2-agent handoff |
| [Day-113](./Day-113/) | 25 Mar 2027 | Create your first agent (end to end) | Build + test a complete first agent |
| [Day-114](./Day-114/) | 26 Mar 2027 | MCP for connecting agents to tools — intro | Explain MCP host / client / server |
| [Day-115](./Day-115/) | 27 Mar 2027 | Agent security: prompt injection, tool permissions & sandboxing | Audit your agent's tool permissions |
| [Day-116](./Day-116/) | 28 Mar 2027 | Agent evaluation & observability; latency, token usage & cost | Log tool calls, tokens + latency for your agent |
| [Day-117](./Day-117/) | 29 Mar 2027 | PROJECT 9 — Web Research Agent with MCP (Day 1 of 3) | Scaffold research agent + MCP tools |
| [Day-118](./Day-118/) | 30 Mar 2027 | PROJECT 9 — Web Research Agent with MCP (Day 2 of 3) | Add multi-step research + citations |
| [Day-119](./Day-119/) | 31 Mar 2027 | PROJECT 9 — Web Research Agent with MCP (Day 3 of 3) | Test 5 research tasks, fix, write README |

### 14. LLM Evaluation *(Days 120–130 • 11 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-120](./Day-120/) | 01 Apr 2027 | Introduction to LLM evaluation; why we need it + Traditional testing vs LLM evaluation; challenges in evaluating LLMs | List what can go wrong without evaluation + Write 5 challenges with examples |
| [Day-121](./Day-121/) | 02 Apr 2027 | Building an evaluation dataset; test cases & expected outputs + Manual vs automated evaluation; rule-based evaluation; LLM-as-a-judge | Build a 20-case dataset for your chatbot + Judge the same 10 outputs 3 ways |
| [Day-122](./Day-122/) | 03 Apr 2027 | Evaluating relevance, correctness, faithfulness & hallucinations + Evaluating helpfulness, coherence, completeness + structured outputs & JSON validity | Score your RAG on faithfulness + Validate JSON outputs + score helpfulness |
| [Day-123](./Day-123/) | 04 Apr 2027 | Evaluating tool calling, prompt quality & different models | Compare 2 models + 2 prompts on one dataset |
| [Day-124](./Day-124/) | 05 Apr 2027 | Evaluating RAG: context precision/recall, faithfulness, answer relevance; retrieval metrics P@K, R@K, MRR, NDCG | Compute retrieval metrics for your RAG |
| [Day-125](./Day-125/) | 06 Apr 2027 | Evaluating agents & multi-step workflows; safety, bias & toxicity | Score an agent run step by step |
| [Day-126](./Day-126/) | 07 Apr 2027 | Evaluating performance: latency, throughput, tokens; cost per request & per successful task | Measure cost + latency for 20 requests |
| [Day-127](./Day-127/) | 08 Apr 2027 | Regression testing; offline vs online evaluation; A/B testing & human feedback | Set up a regression test set |
| [Day-128](./Day-128/) | 09 Apr 2027 | Frameworks: Ragas, DeepEval, Inspect; building an automated evaluation pipeline | Run Ragas or DeepEval on your RAG |
| [Day-129](./Day-129/) | 10 Apr 2027 | PROJECT 10 — Compare Multiple LLMs Using the Same Evaluation Dataset (Day 1 of 2) | Run 2-3 models on your dataset |
| [Day-130](./Day-130/) | 11 Apr 2027 | PROJECT 10 — Compare Multiple LLMs Using the Same Evaluation Dataset (Day 2 of 2) | Write up results: quality vs cost vs latency |

### 15. LLM Observability *(Days 131–140 • 10 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-131](./Day-131/) | 12 Apr 2027 | Introduction to LLM observability; monitoring vs observability + Why LLM apps need observability; challenges in observing them | List what monitoring misses + List 5 observability challenges |
| [Day-132](./Day-132/) | 13 Apr 2027 | Logging LLM requests & responses; distributed tracing + Tracing multi-step chains & workflows; monitoring prompt & response data | Add structured logging to your app + Trace one full chain end to end |
| [Day-133](./Day-133/) | 14 Apr 2027 | Tracking token usage (input/output/total) + LLM API costs & cost per request | Build a token + cost log |
| [Day-134](./Day-134/) | 15 Apr 2027 | Measuring latency: TTFT & total response time; monitoring streaming responses | Measure TTFT for streaming vs non-streaming |
| [Day-135](./Day-135/) | 16 Apr 2027 | Tracking model usage, errors, retries & timeouts; rate limits & API failures | Add error + retry tracking |
| [Day-136](./Day-136/) | 17 Apr 2027 | Monitoring prompt & model versions; observability for RAG & agents | Version your prompts; trace RAG + agent runs |
| [Day-137](./Day-137/) | 18 Apr 2027 | Monitoring hallucinations, quality & safety signals; dashboards & alerts | Add a quality/safety alert rule |
| [Day-138](./Day-138/) | 19 Apr 2027 | OpenTelemetry for LLM observability; Prometheus + Grafana; Loki; Jaeger/Tempo | Wire OpenTelemetry + a Grafana dashboard |
| [Day-139](./Day-139/) | 20 Apr 2027 | PROJECT 11 — Dashboard for Latency, Token Usage, Errors & Cost (Day 1 of 2) | Build the dashboard |
| [Day-140](./Day-140/) | 21 Apr 2027 | PROJECT 11 — Dashboard for Latency, Token Usage, Errors & Cost (Day 2 of 2) | Test with live traffic, add alerts, write README |

### 16. GenAI Security & Guardrails *(Days 152–162 • 11 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-152](./Day-152/) | 03 May 2027 | Introduction to GenAI security; traditional vs GenAI security + OWASP Top 10 for LLM Applications | List the new risks GenAI adds + Map each OWASP item to your apps |
| [Day-153](./Day-153/) | 04 May 2027 | Prompt injection (direct & indirect), jailbreaking & system prompt leakage + Sensitive information disclosure; PII detection, redaction & data privacy | Test injection + leakage on your app + Add PII redaction to inputs + logs |
| [Day-154](./Day-154/) | 05 May 2027 | Training data leakage, insecure output handling, input validation & sanitisation + Insecure tool calling, excessive agency, unauthorised tool access & privilege escalation | Add input validation + output sanitisation + Audit + least-privilege your agent tools |
| [Day-155](./Day-155/) | 06 May 2027 | RAG security: data leakage, access control, vector DB tenant isolation, poisoned documents | Add document-level access control |
| [Day-156](./Day-156/) | 07 May 2027 | Model DoS, token abuse, rate limiting & cost attacks; supply chain security | Add rate limits + quotas |
| [Day-157](./Day-157/) | 08 May 2027 | Securing LLM APIs: auth, API keys, secrets management, secure logging & audit trails | Rotate keys; move secrets to a vault/.env |
| [Day-158](./Day-158/) | 09 May 2027 | Human approval for high-impact actions; guardrails — input/output filters & policy enforcement | Add input + output guardrails |
| [Day-159](./Day-159/) | 10 May 2027 | Adversarial testing & red-teaming; security evaluation & regression testing | Red-team your app with 10 attacks |
| [Day-160](./Day-160/) | 11 May 2027 | Responsible AI: bias, fairness, transparency; compliance, governance & data retention | Write a short responsible-AI note for your app |
| [Day-161](./Day-161/) | 12 May 2027 | PROJECT 12 — Secure an LLM App Against Prompt Injection & Data Leakage (Day 1 of 2) | Harden one app: guardrails + redaction |
| [Day-162](./Day-162/) | 13 May 2027 | PROJECT 12 — Secure an LLM App Against Prompt Injection & Data Leakage (Day 2 of 2) | Red-team it again, write the security README |

### 17. GenAI Cost Optimization *(Days 163–174 • 12 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-163](./Day-163/) | 14 May 2027 | Introduction to cost optimization; cost structure of GenAI apps + LLM API pricing: input/output/cached tokens; cost per request & per user | Break down cost for one of your apps + Calculate cost per request for 3 models |
| [Day-164](./Day-164/) | 15 May 2027 | Comparing provider pricing & limits; model selection & model routing + Prompt optimization to reduce tokens; context management & token budgeting | Build a routing rule: small vs large model + Cut tokens 30% on one prompt without losing quality |
| [Day-165](./Day-165/) | 16 May 2027 | Controlling max output tokens; prompt caching & provider-side caching + Semantic caching; batch inference & async processing | Add caching; measure savings + Add semantic cache for repeated queries |
| [Day-166](./Day-166/) | 17 May 2027 | Streaming vs non-streaming trade-offs; embedding model & RAG cost optimization | Optimise chunking + Top-K for cost |
| [Day-167](./Day-167/) | 18 May 2027 | Reranking & retrieval cost trade-offs; fine-tuning vs prompting vs RAG — cost comparison | Compare the three approaches by cost |
| [Day-168](./Day-168/) | 19 May 2027 | Self-hosting open-weight models vs managed APIs; quantization | Compare self-host vs API cost for one model |
| [Day-169](./Day-169/) | 20 May 2027 | GPU utilisation & throughput; autoscaling; serverless vs dedicated GPU | Note when each deployment fits |
| [Day-170](./Day-170/) | 21 May 2027 | Optimising agent costs: tool calls, iterations & model usage; avoiding infinite loops | Add iteration + cost caps to your agent |
| [Day-171](./Day-171/) | 22 May 2027 | Rate limiting, quotas & budget controls; cost monitoring & alerts | Add a budget alert |
| [Day-172](./Day-172/) | 23 May 2027 | FinOps for GenAI: budgeting, forecasting & cost allocation | Make a monthly GenAI budget for your apps |
| [Day-173](./Day-173/) | 24 May 2027 | PROJECT 13 — GenAI Cost Dashboard & Reduce Cost Without Sacrificing Quality (Day 1 of 2) | Build the cost dashboard |
| [Day-174](./Day-174/) | 25 May 2027 | PROJECT 13 — GenAI Cost Dashboard & Reduce Cost Without Sacrificing Quality (Day 2 of 2) | Cut cost on one app, prove quality held, write README |

### 18. Model Context Protocol (MCP) *(Days 141–151 • 11 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-141](./Day-141/) | 22 Apr 2027 | Introduction to MCP; why we need it; problems MCP solves + MCP vs traditional API integration; MCP architecture & core components | List 5 integration pains MCP removes + Draw host / client / server |
| [Day-142](./Day-142/) | 23 Apr 2027 | MCP communication lifecycle; protocol & JSON-RPC basics + MCP transports: STDIO & Streamable HTTP | Trace one MCP tool call + Build one server each way |
| [Day-143](./Day-143/) | 24 Apr 2027 | MCP tools vs resources vs prompts | Expose one of each from a server |
| [Day-144](./Day-144/) | 25 Apr 2027 | Building your first MCP server + custom tools | Build an MCP server with 3 tools |
| [Day-145](./Day-145/) | 26 Apr 2027 | Implementing MCP resources & prompts; building an MCP client | Build a client that uses your server |
| [Day-146](./Day-146/) | 27 Apr 2027 | Connecting an LLM app to an MCP server; connecting agents to multiple MCP servers | Connect one agent to 2 MCP servers |
| [Day-147](./Day-147/) | 28 Apr 2027 | MCP server discovery & tool selection; auth & security; local vs remote servers | Add auth + audit tool selection |
| [Day-148](./Day-148/) | 29 Apr 2027 | Error handling, logging & debugging MCP servers; testing & evaluating integrations | Test + debug your MCP integration |
| [Day-149](./Day-149/) | 30 Apr 2027 | Deploying & monitoring remote MCP servers | Deploy your MCP server; add monitoring |
| [Day-150](./Day-150/) | 01 May 2027 | PROJECT 14 — MCP Server for a Custom REST API (Day 1 of 2) | Build MCP server wrapping a REST API |
| [Day-151](./Day-151/) | 02 May 2027 | PROJECT 14 — MCP Server for a Custom REST API (Day 2 of 2) | Test with an agent, write README |

### 19. Deployment *(Days 175–180 • 6 days)*

| Day | Date | Topic | Hands-On Build (45 min) |
| :---: | :--- | :--- | :--- |
| [Day-175](./Day-175/) | 26 May 2027 | Introduction to AI system deployment; dev vs staging vs production + Monolithic vs microservices architecture; AI application architecture | Define dev/staging/prod for your app + Draw your app's production architecture |
| [Day-176](./Day-176/) | 27 May 2027 | Containerization with Docker; images & containers; Docker Compose + Environment variables & secrets; production configuration | Dockerise one GenAI app + Move all secrets to env config |
| [Day-177](./Day-177/) | 28 May 2027 | CI/CD fundamentals + GitHub Actions | Add a CI pipeline: test + build on push |
| [Day-178](./Day-178/) | 29 May 2027 | AWS deployment | Deploy your app on AWS (or Vercel + AWS backend) |
| [Day-179](./Day-179/) | 30 May 2027 | PROJECT 15 — Deploy a GenAI Project on Production (Day 1 of 2) | Deploy + smoke-test in production |
| [Day-180](./Day-180/) | 31 May 2027 | PROJECT 15 — Deploy a GenAI Project on Production (Day 2 of 2) | Final check: logs, costs, README + portfolio link |

