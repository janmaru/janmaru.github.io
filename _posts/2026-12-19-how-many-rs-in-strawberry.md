---
title: "How many r's in strawberry?"
date: 2026-12-19
author: Mauro Ghiani
category: AI
tags: [LLM, Tokenization, Tokens, Agents, Qwen]
excerpt: "A language model does not see letters, only tokens. Why the strawberry test is not a counting flaw, and how a tool solves it"
---

![Strawberry Jam: a robot at a quiz show answers the host "No, thanks. I have a subscription." when offered to buy a vowel](/assets/images/strawberry-jam.png)

One of the most famous AI fails is its answer to the question “How many r’s are in strawberry?” Many people said “It can’t even count”, or “It’s a bug that will eventually be fixed”. But these reactions show a fundamental misunderstanding of how LLMs work. First of all, a language model **does not see letters**, so it cannot count letters it never sees. The only things it sees are **tokens**. In fact, it computes the **probabilities of the next token**.

## The test that went viral

So, how many r’s are in strawberry? Many chatbots answered 2, while there are 3.

## The myth: it reads, then miscounts

The uproar came from a common belief: once you prompt the question, the model reads it, miscounts and answers. You can try it yourself. You can run a small model entirely in the browser, Qwen2.5, set to always pick the most likely token. The answer is 2. If you look at the probabilities of each candidate, 3 is the second choice, at 22.5%. It **did not count**: it picked the **most likely number**.

## What the model actually sees

Before the model sees anything, there’s a function called a **tokenizer** that takes text as input and returns tokens. Each model family has its own tokenizer. It cuts the text into pieces from a fixed vocabulary, and each piece has its own number. The model **only ever sees the numbers**. You can see for yourself in this table how Qwen’s tokenizer turns the question into numbers:

| How | ␣many | ␣r | ‘s | ␣are | ␣in | ␣strawberry | ? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4340 | 1657 | 435 | 594 | 525 | 304 | **72600** | 30 |

In English the space separates words, but the tokenizer attaches it to the word that follows: the token is “␣strawberry”, space included. The model sees the **whole token**, a single number, **not the letters inside it**. “␣strawberry” with a space in front is not the same as “strawberry” without it: “strawberry” without the space is not in the vocabulary as a whole, so it is split into smaller pieces. The same holds across tokenizers of very different sizes:

| Tokenizer | Vocabulary (tokens) | “␣strawberry” | “strawberry” | “Strawberry” |
| --- | --- | --- | --- | --- |
| o200k\_base (GPT-4o) | 200,019 | 101830 | st · raw · berry | Str · aw · berry |
| Qwen2.5 | 151,665 | 72600 | str · aw · berry | Str · aw · berry |
| SmolLM2 | 49,152 | 35199 | st · raw · berry | St · raw · berry |

Tokens measured with each model’s own tokenizer (tiktoken for o200k\_base, the Hugging Face tokenizer files for Qwen2.5 and SmolLM2).

To count the r’s, the model would have to know, from training, how token 72600, that is “␣strawberry”, is spelled. Since it has only a vague idea, it falls back on what it always does: it **picks the most likely token**.

## Letter by letter, the r’s become countable

Write the same word two ways and give it to Qwen2.5:

| Written as | Tokens | Count |
| --- | --- | --- |
| The word | ␣strawberry = 72600 | 1 |
| Separate letters | s 82 · ␣t 259 · **␣r 435** · ␣a 264 · ␣w 289 · ␣b 293 · ␣e 384 · **␣r 435** · **␣r 435** · ␣y 379 | 10 |

As a single token, Qwen answers 2 with 39.1% probability; 3 comes second, at 22.5%. With separate letters, each r is the same token, 435, three times. Now there is something to count.

That is why a simple trick works: ask the model to **write the word letter by letter first**, and only then to count.

## What today’s models do: they write code

Ask Gemini, or another recent model, the same question. It does not guess from tokens. It **writes four lines of Python**; the app runs them and gives the result back to the model, which reports it:

```python
word = "strawberry"
count_r = word.count("r")
positions = [i + 1 for i, ch in enumerate(word) if ch == "r"]
print(f"count: {count_r}, positions (1-based): {positions}")
```

Output: `count: 3, positions (1-based): [3, 8, 9]`

The simple fact we learn from this experiment is that LLMs, by themselves, **do not have agency**. They are not able to interact with the file system, a database or the network, for instance. So how do they do it, as we see in Claude Code? It is simply **fine-tuning**, a part of post-training: it teaches them to **stop and ask for a tool**, a deterministic program, in order to achieve a goal. A program around them, such as Claude Code, runs it and returns the result.

## What to take away

What we have witnessed is not a counting flaw. It’s the very way the model works. We should not anthropomorphize this agent. **The model does not count.** Newer models can find some way to give you a correct answer if correctly fine-tuned. The most important thing to remember is that **an LLM without agency is not very useful**.

- The word arrives as a single number, 72600: the space is part of the piece.
- The model does not count: it picks the most likely number, 2 (39.1%); 3 was second (22.5%).
- Written with separate letters, each r is the same token, 435, and can be counted. Or a tool does the counting.

In everyday work, for any task on letters (counting them, reversing a word, checking spelling), have the model **spell the word out first**, or ask it to **use code**.

Or, as a robot on a TV quiz show might put it when offered a vowel: “No, thanks. I have a subscription.” It never buys letters one at a time: it already pays for tokens.

## Go deeper

- [Fu et al., “Why Do Large Language Models (LLMs) Struggle to Count Letters?” (2024)](https://arxiv.org/abs/2412.18626)
- [Edman et al., “CUTE: Measuring LLMs’ Understanding of Their Tokens” (EMNLP 2024)](https://aclanthology.org/2024.emnlp-main.177)
- [Karpathy, “Let’s build the GPT Tokenizer” (video, 2024)](https://www.youtube.com/watch?v=zduSFxRajkE)
- [AI by Hand, “Generate Text”: a small model in the browser and the tokens it weighed (2026)](https://pro.byhand.ai/workflow/generate)
