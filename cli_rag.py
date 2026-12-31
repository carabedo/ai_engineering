from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.readers.file import PDFReader

# 1. Ultra-lightweight models + keep_alive=0 frees RAM right after each response
Settings.llm = Ollama(
    model="llama3.2:1b",
    request_timeout=120.0,
    keep_alive=0,
    additional_kwargs={
        "repeat_penalty": 1.2,
        "num_predict": 256,
        "temperature": 0.1,
    },
)
Settings.embed_model = OllamaEmbedding(
    model_name="all-minilm",
    base_url="http://localhost:11434",
)

# 2. Load & Index (properly parsing PDFs)
print("Loading and indexing ./data ...")
documents = SimpleDirectoryReader(
    "./data",
    file_extractor={".pdf": PDFReader()},
    exclude_hidden=True,
).load_data()

index = VectorStoreIndex.from_documents(documents)

chat_engine = index.as_chat_engine(
    chat_mode="context",  # Stops it from rewriting and dropping "firma electrónica"
    similarity_top_k=4,
    system_prompt=(
        "Eres un asistente que responde ÚNICAMENTE usando el contexto proporcionado. "
        "Si la respuesta no está en el contexto, responde exactamente: 'No está en el documento'. "
        "No inventes ni agregues información externa."
    ),
    verbose=False,
)

print("\nReady! Type 'exit' to quit.\n")

# 3. Lightweight terminal chat loop (No browser, no Streamlit)
while True:
  prompt = input("You: ").strip()
  if not prompt or prompt.lower() in {"exit", "quit"}:
    break

  response = chat_engine.chat(prompt)
  print(f"\nBot: {response.response}\n")

  print("--- Retrieved Chunks ---")
  for i, node in enumerate(response.source_nodes, 1):
    print(f"[{i}] (score {node.score:.3f}):\n{node.node.get_content()}\n")
  print("------------------------\n")
