import streamlit as st
from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

st.set_page_config(page_title="Local RAG", page_icon="🦙")
st.title("🦙 Local Conversational RAG")

Settings.llm = Ollama(model="llama3.2:1b", request_timeout=120.0)
Settings.embed_model = OllamaEmbedding(
    model_name="nomic-embed-text", base_url="http://localhost:11434"
)  #


@st.cache_resource(show_spinner="Reading and indexing your documents locally...")
def load_index():
  documents = SimpleDirectoryReader("./data").load_data()
  return VectorStoreIndex.from_documents(documents)


index = load_index()

# 3. Initialize the Chat Engine (bump top_k from 2 to 5)
if "chat_engine" not in st.session_state:
  st.session_state.chat_engine = index.as_chat_engine(
      chat_mode="condense_plus_context",
      similarity_top_k=5,
      verbose=True,
  )

if "messages" not in st.session_state:
  st.session_state.messages = [{
      "role": "assistant",
      "content": "Ask me anything about your local document!",
  }]

for message in st.session_state.messages:
  with st.chat_message(message["role"]):
    st.markdown(message["content"])

if prompt := st.chat_input("Ask a question..."):
  st.session_state.messages.append({"role": "user", "content": prompt})
  with st.chat_message("user"):
    st.markdown(prompt)

with st.chat_message("assistant"):
      with st.spinner("Thinking locally..."):
        response = st.session_state.chat_engine.chat(prompt)
        st.markdown(response.response)

        # Show exactly what chunks LlamaIndex retrieved
        with st.expander("🔍 Ver fragmentos recuperados (Sources)"):
          for i, node in enumerate(response.source_nodes, 1):
            st.markdown(f"**Chunk {i} (score: {node.score:.3f}):**")
            st.text(node.node.get_content()[:500])

        st.session_state.messages.append(
            {"role": "assistant", "content": response.response}
        )