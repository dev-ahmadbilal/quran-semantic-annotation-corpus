# Scripts

Analysis and validation utilities for the QSAC dataset. All scripts run from
the project root and resolve file paths automatically — no configuration needed.

```bash
python3 scripts/<script_name>.py
```

---

## Dependencies

```bash
pip install numpy scikit-learn
# tag_collision.py also requires Ollama running locally: https://ollama.com
```

---

## Script Reference

### `stats_avg_tags.py`
Prints the average number of tags assigned per verse across the dataset.

```bash
python3 scripts/stats_avg_tags.py
# Average number of tags per row: 2.62
```

---

### `ontology_summary.py`
Prints ontology structure statistics (domain/category/tag counts) and flags
any duplicate names.

```bash
python3 scripts/ontology_summary.py
# ===== SUMMARY =====
# Domains: 18
# Categories: 70
# Tags: 338
```

---

### `ontology_distribution.py`
Prints tag, category, and domain frequency counts across the dataset, sorted
from most to least common.

```bash
python3 scripts/ontology_distribution.py
# === Tag Distribution ===
# Disbelief: 786
# Divine Punishment: 536
# ...
# === Domain Distribution ===
# Aqeedah (Islamic Creed): 4911
# ...
```

---

### `validate_tags.py`
Finds verses whose tags are not defined in the ontology and writes them to a
CSV. Useful for quality-checking annotation batches.

```bash
python3 scripts/validate_tags.py
```

Configure `ONTOLOGY_FILE` and `INPUT_CSV` at the top of the script.
**Output:** `invalid_tags.csv`

---

### `list_tags.py`
Prints every tag name defined in the ontology, sorted alphabetically.

```bash
python3 scripts/list_tags.py
```

---

### `tag_collision.py`
Detects semantically overlapping tags in the ontology using embedding cosine
similarity. Pairs above the 0.85 threshold are printed as candidates for
merging or refining.

Requires [Ollama](https://ollama.com) running locally with the
`qwen3-embedding:8b` model:

```bash
ollama pull qwen3-embedding:8b
python3 scripts/tag_collision.py
```
