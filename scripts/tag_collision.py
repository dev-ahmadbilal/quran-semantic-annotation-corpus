import json
import urllib.request
import urllib.error
import numpy as np
import time
from sklearn.metrics.pairwise import cosine_similarity

MODEL_NAME = "qwen3-embedding:8b"
OLLAMA_URL = "http://localhost:11434/api/embed"

# Load ontology
with open("../../data/ontology/qsac-ontology.json") as f:
    ontology = json.load(f)

def ollama_embed(texts, model=MODEL_NAME):
    """Call Ollama /api/embed endpoint. Returns list of embedding vectors."""
    payload = json.dumps({
        "model": model,
        "input": texts,
    }).encode("utf-8")

    req = urllib.request.Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
    )

    try:
        resp = urllib.request.urlopen(req, timeout=300)
        result = json.loads(resp.read().decode("utf-8"))
        return result["embeddings"]
    except Exception as e:
        print(f"\n❌ Ollama error: {e}")
        return None

tags = []

for domain in ontology.get("domains", []):
    for category in domain.get("categories", []):
        for tag in category.get("tags", []):
            # Use structured text for better embedding context
            text = f"""
            Tag: {tag['name']}
            Description: {tag.get('description', '')}

            Primary keywords:
            {", ".join(tag.get("keywords", {}).get("primary", []))}

            Secondary keywords:
            {", ".join(tag.get("keywords", {}).get("secondary", []))}
            """

            tags.append({
                "name": tag["name"],
                "text": text.strip()
            })

print(f"Loaded {len(tags)} tags from ontology.")

# Create embeddings
print("\n[1/2] Generating embeddings...")
embeddings_list = []
start_time = time.time()

for i, t in enumerate(tags):
    emb = ollama_embed(t["text"])
    if emb and len(emb) > 0:
        # ollama_embed returns [[v1, v2...]] if input is a string
        embeddings_list.append(emb[0])
    
    if (i + 1) % 10 == 0 or (i + 1) == len(tags):
        elapsed = time.time() - start_time
        print(f"\r      Progress: {i+1}/{len(tags)} tags embedded... ({elapsed:.1f}s)", end="", flush=True)

print("\n\n[2/2] Comparing pairs for collisions...")
# Convert to 2D numpy array: (n_tags, embedding_dim)
embeddings_matrix = np.array(embeddings_list)

# Compare pairwise similarity
threshold = 0.85
collisions = 0

# Vectorized cosine similarity is much faster than nested loops
# This calculates one matrix of (n_tags x n_tags)
sim_matrix = cosine_similarity(embeddings_matrix)

# Print results
print(f"{'Tag A':30} | {'Tag B':30} | {'Similarity'}")
print("-" * 75)

for i in range(len(tags)):
    for j in range(i + 1, len(tags)):
        sim = sim_matrix[i][j]
        if sim > threshold:
            print(f"{tags[i]['name']:30} | {tags[j]['name']:30} | {sim:.3f}")
            collisions += 1

print("-" * 75)
print(f"Analysis complete. Found {collisions} potential collisions above {threshold} threshold.")