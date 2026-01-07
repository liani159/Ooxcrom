from langchain_huggingface import HuggingFaceEmbeddings
#caricamento del modello di embedding
print("caricamento del modello di Embedding")
model_name = "paraphrase-multilingual-MiniLM-L12-v2"
embedding_model = HuggingFaceEmbeddings(model=model_name)
print("Done")