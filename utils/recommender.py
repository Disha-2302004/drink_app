import pandas as pd
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# -------------------------
# Load dataset
# -------------------------
def load_data():
    return pd.read_csv("data/cleaned_carbonated_drinks.csv")

# -------------------------
# Build embeddings + FAISS index
# -------------------------
def build_index(data):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    texts = (
        data["FlavorProfile"].fillna("") + " " +
        data["UseCase"].fillna("") + " " +
        data["HealthTags"].fillna("") + " " +
        data["Type"].fillna("")
    ).tolist()
    embeddings = model.encode(texts, show_progress_bar=True)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings, dtype="float32"))
    return model, index, embeddings

# -------------------------
# Get Recommendations
# -------------------------
def get_top_k_recommendations(query_embedding, k, df, faiss_index):
    D, I = faiss_index.search(query_embedding, k)
    results = df.iloc[I[0]].copy()
    results["score"] = 1 - D[0] / 2
    return results

# -------------------------
# Evaluation
# -------------------------
def get_relevant_items(user_input, df):
    rel = pd.Series([True] * len(df))

    if user_input.get("flavor"):
        flavor = user_input["flavor"].strip().lower()
        rel = rel & df["FlavorProfile"].str.lower().str.contains(flavor, na=False)

    if user_input.get("use_case"):
        case = user_input["use_case"].strip().lower()
        rel = rel & df["UseCase"].str.lower().str.contains(case, na=False)

    if user_input.get("tags"):
        tokens = [t.strip().lower() for t in user_input["tags"].replace(",", " ").split() if t.strip()]
        if tokens:
            tag_mask = pd.Series([False] * len(df))
            for t in tokens:
                tag_mask = tag_mask | df["HealthTags"].str.lower().str.contains(t, na=False)
            rel = rel & tag_mask

    if user_input.get("type"):
        drink_type = user_input["type"].strip().lower()
        rel = rel & df["Type"].str.lower().str.contains(drink_type, na=False)

    return set(df.loc[rel, "ProductName"].astype(str).tolist())

def evaluate_model(user_input, query_embedding, k, df, faiss_index):
    recs = get_top_k_recommendations(query_embedding, k, df, faiss_index)
    recommended = set(recs["ProductName"].astype(str).tolist())
    relevant = get_relevant_items(user_input, df)

    if not relevant:
        return {"precision": None, "recall": None, "f1": None}

    true_pos = len(recommended & relevant)
    prec = true_pos / len(recommended) if recommended else 0
    rec = true_pos / len(relevant) if relevant else 0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0
    return {"precision": prec, "recall": rec, "f1": f1}
