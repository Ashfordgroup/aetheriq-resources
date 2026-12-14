# Edition 29 quickstart: the ten-question search test

Time: about 30 minutes. You need a search or AI answer tool your team already uses, and documents whose answers you know.

## Pick the questions

Write ten questions before you search:

- Five exact ones: a part number, a customer or product name, a contract clause number, an error code, and a rare internal term.
- Five paraphrases: ask in different words from the document. If the policy says "terminate the agreement," ask how to cancel the contract.

For each question, note the document and passage that should answer it.

## Run and score

For each question, record:

| Question | Exact or paraphrase | Right passage found? | Place in results | Answer correct? | Citation shown? |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Score retrieval first. If the right passage never appeared, the model had nothing solid to answer from, however smooth the reply sounded.

## Read the result

- Exact questions fail: keyword search may be missing or weak. Ask the vendor about BM25 or another exact-word search running beside meaning search.
- Paraphrases fail: meaning search, chunk size, or the embedding model may be the problem.
- Right passage appears low: ask whether a reranker reads the question and shortlisted passages together.
- Right passage appears, answer still wrong: that is a generation or prompt problem, not a search problem.

## Keep the test

Save the ten questions and expected passages. Run them again after any vendor model, chunking, or search change. Ten questions will not prove a system, but they will catch the failures your staff would hit first.

Background source: https://sysart.consulting/engineering/hybrid-search/
