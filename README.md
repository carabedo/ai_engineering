# AI Engineering from Scratch: 2027 course

Self-study, project-based · Built December 2026

## How this course works

**Goal:** get hired as an AI engineer focused on evals and agents, with Forward Deployed Engineer (FDE) as a second track. You build each core piece yourself before using a framework.

**Assumed:** you know data science and deep learning basics, and need no lessons on Python or REST APIs.

**Setup:** Ollama or Hugging Face Transformers, on your machine or a free Colab T4 GPU. Free GPU access is not guaranteed and sessions reset, so save your work to GitHub or Drive.

**Models to start with:** a small Qwen 3.5 size for fast iteration and `gemma4:e4b` for tool calling. Try `gpt-oss:20b` if your memory allows; it is a tight fit. Check the current list before you start, since it changes often.

**Rule:** move on only when the module’s check passes. Keep everything in one repository that grows module by module.

**Order:** follow the modules as numbered. Modules 1 and 3 are quick reviews, and 4–7 deserve most of your effort.

**Milestone:** one deployed agent with published eval results.

## Module 1: Running a model (quick review)

**Learn:** tokenization, chat templates, context windows, KV cache, sampling (temperature, top-p), quantization.

**Build:** a small client that streams from a local model, plus a script comparing two quantizations on speed, memory and answer quality.

**Check:** you can explain why the same prompt gives different outputs and what limits context length on your GPU.

## Module 2: Prompts and structured output

**Learn:** system prompts, few-shot examples, JSON schemas, validation with Pydantic, retries.

**Build:** an extractor that turns messy text into validated records.

**Check:** you have measured the share of valid and correct outputs on a fixed test set.

## Module 3: Evals, early (quick review)

**Learn:** golden datasets, exact-match and rubric scoring, model-as-judge and its biases, latency and cost per task.

**Build:** a test harness you will reuse in every later module, drawing on your benchmark experience.

**Check:** one command tells you whether a change made things better or worse.

## Module 4: The agent loop from scratch

**Learn:** tool calling, the call–execute–observe loop, stop conditions, error handling.

**Build:** an agent with three tools (calculator, file reader, web search) and no framework.

**Check:** it recovers from a failing tool, never loops past your limit, and you have measured its task success rate.

## Module 5: Agentic web search

**Learn:** query fan-out, page fetching and cleaning, deduplication, reranking, context budgeting, citations.

**Build:** your query-to-context prototype.

**Check:** on a set of obscure and recent questions, you know how often answers are right and supported by their sources.

## Module 6: RAG from scratch

**Learn:** chunking, BM25, embeddings, hybrid search, rerankers, retrieval metrics (recall@k, MRR).

**Build:** retrieval with NumPy first, then move it to a vector database such as Chroma or pgvector.

**Check:** you can show which change improved retrieval, with numbers.

## Module 7: Production

**Learn:** FastAPI serving, async and queues, caching, tracing, Docker, CI that runs your evals, serving engines such as vLLM.

**Build:** deploy your search and RAG agent with logs, traces and a usage limit, and publish its eval results.

**Check:** someone else can run it from your README.

## Module 8: Context, memory and state

**Learn:** context engineering, summarization, short and long-term memory, checkpoints, human approval steps.

**Build:** add memory and resumable runs to your agent.

**Check:** a long task survives a restart.

## Module 9: Frameworks, MCP and multiple agents

**Learn:** LangGraph, the Model Context Protocol (MCP), supervisor and worker patterns, when one agent is enough.

**Build:** expose your search tool as an MCP server and rebuild your agent in LangGraph.

**Check:** you can compare your hand-written and framework versions on your evals.

## Module 10: Fine-tuning small models

**Learn:** when to prompt, retrieve or fine-tune; LoRA and QLoRA; dataset preparation.

**Build:** fine-tune a small model on tool calling or extraction.

**Check:** a before-and-after comparison on held-out data.

## Module 11: Security

**Learn:** prompt injection (including through web pages and documents), least-privilege tools, sandboxing, data privacy.

**Build:** a set of attacks against your own agent, then defenses.

**Check:** you can report which attacks still succeed.

## Module 12: Capstone and job search

**Build:** one end-to-end product for a real problem, for example a research assistant combining web search and private documents.

**Show:** a repository with an architecture diagram, eval results, known failures, cost per task and a short demo video.

**Practice:** designing a RAG or agent system aloud, debugging a bad answer, and explaining your trade-offs. Start applying to eval and agent roles once your agent from module 7 is live.

**FDE track:** take one real user’s problem from discovery to a deployed solution, and write up the scope, success criteria and result.

**CV:** add the deployed project with a link. If you have taken a client problem from discovery to deployment at Scale, add that story too. Check each role’s location rules before applying from Argentina.

## Working habit and optional tracks

Use an AI coding agent (such as Claude Code) after you have built a piece by hand, and review everything it writes. Claude Code is a paid tool, so it is optional here.

Add only if target job ads ask for them: voice (speech-to-text and text-to-speech), vision and document understanding, a cloud platform, Kubernetes.
