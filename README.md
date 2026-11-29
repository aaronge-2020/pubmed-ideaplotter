# Cardiology IdeaPlotter

The original [IdeaPlotter](https://github.com/Obsolete-Robot/IdeaPlotter) explorer, adapted from its MIT-licensed source to plot cardiology papers instead of Steam games. Open [the public GitHub Pages site](https://aaronge-2020.github.io/pubmed-ideaplotter/).

- Search for a title or PMID; select 2–8 papers, draw a lasso, click a projected hole, or search the map for a sparse blend.
- The cloud, layouts, interaction and gap candidates come from the original explorer and Python gap engine. The Pages transport compares full 768-dimensional, normalized MedCPT paper vectors from this **cardiology sample**. On Pages, the study outline is a template, not a generative model result; the distance and neighboring papers describe the blend, not the outline. This is not evidence that a study idea is unpublished.
- Study outlines are for research design only. The site uses no API credentials or patient data. Titles and PMIDs link to PubMed; published abstracts are not repackaged in the Pages data.
- The corpus is title/abstract-screened, not a complete cardiology index or a systematic review. See [the exact scope and source metadata](https://aaronge-2020.github.io/pubmed-ideaplotter/cardiology/provenance.json). Embeddings: precomputed NCBI MedCPT article features, collected in the [public source snapshot](https://huggingface.co/datasets/slinusc/PubMedAbstractsSubsetEmbedded).

## Run the original Python pipeline locally

From the folder containing the Python source:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
./run.sh download --include-recent
./run.sh build --limit 4500 --clusters 28
./run.sh voids --candidates 256 --top 32
./run.sh serve --open
```

The default query is in `specs/query.txt`. The local server supports genuine MedCPT re-embedding and re-scoring of a written draft. It defaults to an offline study-design scaffold; to use a locally installed generative model, pass `--backend ollama --model <your-installed-model>` when serving. The browser-only site does not run Python or pretend to provide that mode. The first local re-score downloads the encoder if needed; allow at least 12 GB for the data and workspace.

MIT notice and exact upstream source pointer are included.

Data license: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) as indicated in the source dataset card. Changes: cardiology filtering and reservoir sampling, unit normalization, computed map/ranks, and removal of abstracts from the hosted export. Original article rights remain with their owners.
