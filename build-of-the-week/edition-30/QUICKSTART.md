# Edition 30 quickstart: the one-page weights and license audit

Time: about 30 minutes. You need the model card and the license file. You do not need to download the model.

## Fill one row per model

| Check | Released, missing, or unclear? | Where you saw it |
|---|---|---|
| Weights (the learned numbers) | | |
| Architecture and configuration | | |
| Tokenizer, if the model uses one | | |
| Inference code (the program that runs it) | | |
| Training code and settings | | |
| Data information (what it trained on, in detail) | | |
| License name and version | | |
| Commercial use limits, including revenue caps | | |
| Hosted service rules | | |
| Attribution or notice rules | | |
| Hardware and memory needed | | |
| Custom runtime code needed? | | |

## Decide in three lines

1. Can we legally use this for the job we have in mind?
2. Can we actually run it on hardware and software we own?
3. If the vendor vanished tomorrow, what would we still hold?

## Worked contrast from Edition 30

DeepSeek-V4.1-Flash-1214: the model card puts the repository and weights under the MIT License. https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214

Fish Audio Realtime1-Mini-Thinker: Fish Audio Community License Agreement Version 1.1. Research, non-commercial use, and limited commercial use below USD 500,000 annual gross revenue are free of charge. Hosted services and commercial use at or above that threshold need a separate written license. The card also says custom code is required to run it. https://huggingface.co/fishaudio/realtime1-mini-thinker

Both are downloadable. Only one is MIT. That is the whole lesson.

Definition used: https://opensource.org/ai
