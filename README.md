# Cardiology IdeaPlotter · Qwen PubMed Atlas

[Open the current public map](https://aaronge-2020.github.io/pubmed-ideaplotter/).

Every in-scope PMID with a published Qwen point is mapped, with no reservoir sampling. The home view is an all-mapped-paper density layer. Zoom in to load interactive tiles containing the individual points, or enter a PMID to jump to its actual point. An in-scope PMID without a published coordinate is explicitly labeled as such, and still has a PubMed link. No coordinates are imputed.

**Scope:** [NCBI PubMed](https://pubmed.ncbi.nlm.nih.gov/) with an inclusive cardiology definition based on MeSH trees and title/abstract terms. Coverage shows the exact query, retrieval date, and counts. It includes related cardiovascular research and any PubMed publication type returned by the query. It is a dated snapshot, not all papers in journals outside PubMed or a live index.

**Coordinates:** [aaekay / PubMed Atlas](https://huggingface.co/datasets/aaekay/pubmed-atlas) at `89ee043d3bf1b25176fcb501771077bf3cdcf902`, 28,460,827 source rows, using Qwen/Qwen3-Embedding-0.6B. License [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adaptations: PMID inclusion join, uint16 map-coordinate quantization, binary sharding, all-point overview density and public visual explorer. The full rows retain their unique PubMed identifiers. The public shards contain coordinates and IDs, not abstracts.

**Idea generation:** The full Qwen view is a 2D map. Its geometry does not establish research novelty. The independent [original MedCPT IdeaPlotter lab](https://aaronge-2020.github.io/pubmed-ideaplotter/idea-lab.html) is kept and labeled separately because its embeddings, corpus and distance measurements differ; this build does not pass Qwen points to its engine. The upstream [Obsolete-Robot/IdeaPlotter](https://github.com/Obsolete-Robot/IdeaPlotter) MIT notice is included.

Use the **Source** link in the app to download the acquisition, build, viewer and verification code. See `specs/plan.md` for the build sequence.
