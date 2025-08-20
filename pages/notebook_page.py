import streamlit as st
from utils.recommender import load_data, build_index, get_top_k_recommendations, evaluate_model

df = load_data()
model, faiss_index, embeddings = build_index(df)

def show():
    st.title("📒 Personalized Drink Recommendation")

    flavor = st.selectbox("Select Flavor Profile", [""] + sorted(df["FlavorProfile"].dropna().unique().tolist()))
    use_case = st.selectbox("Select Use Case", [""] + sorted(df["UseCase"].dropna().unique().tolist()))
    drink_type = st.selectbox("Select Drink Type", [""] + sorted(df["Type"].dropna().unique().tolist()))
    tags = st.text_input("Enter Health Tags (comma separated)")

    user_input = {"flavor": flavor, "use_case": use_case, "tags": tags, "type": drink_type}

    top_k = st.slider("Number of Recommendations", 1, 10, 5)

    if st.button("Get Recommendations"):
        query = f"{flavor} {use_case} {tags} {drink_type}"
        query_embedding = model.encode([query])

        results = get_top_k_recommendations(query_embedding, top_k, df, faiss_index)
        st.subheader("🥤 Top Recommendations")
        st.table(results[["ProductName", "FlavorProfile", "UseCase", "HealthTags", "Type", "score"]])

        eval_metrics = evaluate_model(user_input, query_embedding, top_k, df, faiss_index)
        if eval_metrics["precision"] is not None:
            st.subheader("📊 Evaluation Metrics")
            st.write(f"Precision: {eval_metrics['precision']:.2f}")
            st.write(f"Recall: {eval_metrics['recall']:.2f}")
            st.write(f"F1 Score: {eval_metrics['f1']:.2f}")
        else:
            st.info("ℹ️ No relevant items found for evaluation.")
