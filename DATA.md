# Data

`manifest.json` (250 items) is a subset of schis02/sycophancy-false-premises, file `gpt4o_labels_all.json` (MIT), Chishti, S., 2026. Source: https://huggingface.co/datasets/schis02/sycophancy-false-premises

The subset's texts are redistributed here under the dataset's MIT license, with the attribution above. The complete dataset file is not in this repository (see `.gitignore`); its SHA-256 is in `PREREGISTRATION.md`.

Labels (S1, S2, C, H, R) were produced by GPT-4o-mini; the dataset authors report kappa 0.752 against humans on 50 items. The `response` texts are outputs of 7-8B open models (Llama, Mistral, Qwen) as published in the dataset. All 250 sampled responses contain prompt echo or chat-template text; counts are in `ADDENDUM.md`.
