---
title: 'When an LLM "thinks", does it really think?'
date: 2026-12-23
author: Mauro Ghiani
category: AI
tags: [LLM, Chain of Thought, Effort, Symbolic AI, Neural Networks, Hinton, Chomsky]
excerpt: "When an LLM “thinks”, it writes: the chain of thought is made of tokens like all the others. What effort changes, and the debate between Hinton and Chomsky on whether it understands"
---

Ask people what goes on inside a language model, and the most common reactions are: "It's a stochastic parrot." "It's not intelligent." "It's just statistics on steroids." "It doesn't know what it says." So many reactions that **deny any understanding**. Others, like Geoffrey Hinton, think the opposite.

## The stochastic parrot

The expression comes from "On the Dangers of Stochastic Parrots", a 2021 paper by Bender, Gebru and others, where they wrote that a large language model handles sequences of linguistic forms according to probabilistic information about how they should combine, but without any pointing to, or any reference to, meaning.

The paper highlighted that every LLM brought about a few risks, such as environmental costs, the ingestion of the bias present in the data without any criticism, and text that is worked on, that is digested, but has no meaning at all, nor any **communicative intent**. Stochastic means that words come out from probabilities and the weights they are related to. This expression, the stochastic parrot, is often attributed to Noam Chomsky, but it was the authors of this paper who started this idea in the first place. There is **form without meaning**, without semantics.

## Chain of thought

So, if a large language model's job is to compute the next probable word, from the input prompt to the output, and eventually to the answer to a question, there is almost no time: no time for reasoning, no time for thinking about it. The answer comes out of it. So **thinking is actually writing steps before the answer**. Without a chain of thought, there is very little pause between the question and the answer. When we apply a chain of thought, the model first writes a plan, figures out the main intermediate steps, and only then, after all this, gives out an answer.

And it's not a new mechanism. The steps are always **tokens generated in the same loop** as always. They stay in the text, and they are treated the same way by the attention mechanism.

Now, there are two forms:

- **Asked in the prompt.** Just write "think step by step". It works with any model, even very small ones like Qwen2.5 and SmolLM2, and helps above all on multi-step problems with large models.
- **Trained into the model.** With reinforcement fine tuning, the model learns to reason on its own, in a separate block between `<think>` and `</think>`, before the answer: o1, DeepSeek-R1, Qwen3, Claude with extended reasoning. It is what shows up as "thinking…". In Claude Code it also matches plan mode: before touching the files, the model writes a plan, and only then carries it out.

## Effort

A chain of thought is something that is a series of steps, a way of reasoning. **Effort is how much the model reasons**: how many tokens it writes before the answer. In Claude Code, you can choose it with `claude --effort high`; the levels are low, medium, high (the default), xhigh and max. With low effort there are few reasoning tokens between the question and the answer; with high effort, many.

This is according to Anthropic's documentation: effort controls how many tokens Claude spends when responding, trading thoroughness for efficiency.

The same idea exists everywhere: `reasoning_effort` in OpenAI, `thinking_level` in Gemini. Qwen3 can only turn reasoning on or off; Qwen2.5 and SmolLM2 have no separate reasoning at all.

## What effort changes

While the model is static, weights, embeddings and attention matrices stay those of training. **Effort does not touch them**: it does not alter the model itself. What is changing is **the text written before the answer**.

1. **The effort level is added to the question.** The chosen level enters the input, together with the question.
2. **With fine tuning, the model learned when to close the reasoning.** At high effort, the token that closes the reasoning, `</think>`, stays unlikely for a long time, and the model keeps writing intermediate steps. At low effort, it closes it early.
3. **The attention mechanism rereads the answer.** Those reasoning tokens stay in the text, so when the model gets to the answer, attention, with the same matrices, works on a longer context.

A verifiable example: in Qwen3, turning reasoning off is just an empty `<think></think>` block that the program adds to the text before the answer. Anthropic has not made public how effort works in Claude: what I describe here is the mechanism of open models.

## Symbolic AI

The question "does it really think?" leads to another. Since thinking means building mental structures, many connect it to the idea of intelligence. And for decades, AI followed two roads.

The first is **symbolic AI**. The rules are written in advance: a person writes them by hand, with symbols and conditions:

```text
if it has whiskers and pointy ears and meows → cat
```

It works where the rules are few and clear, as in the expert systems of the 1970s and 1980s. MYCIN (Stanford, from 1972) recommended antibiotics for blood infections with about 600 hand-written rules. But the world and language are full of exceptions, and **every exception needs a new rule**: a cat without a tail, a photo in the dark, a word with two meanings.

## Neural networks

The second road: neural networks **derive the rules from examples**. Millions of examples with the right answer ("cat", "dog") go through the network: an input layer, hidden layers, an output layer that says "cat 0.94, dog 0.05". Training corrects the weights until the answers come out right.

Nobody writes the rules: the network builds its own representations. It is the road that won, and it is the road of LLMs: they learned language from examples.

## Hinton: empiricism

Geoffrey Hinton is one of the fathers of neural networks: Nobel Prize in Physics 2024, together with John Hopfield. His position, in his interviews after the Nobel: **intelligence is learning from experience**, and LLMs learn exactly that way.

1. **Each word is a vector:** cat → \[0.21 · −1.3 · 0.8 · …\], the embeddings.
2. **The vectors capture the context:** "the", "cat", "sleeps" interact layer after layer, through attention.
3. **The meaning emerges:** an animal at rest.

The way we learn: from experience, not from hand-written rules. For Hinton, LLMs understand language more or less as we do, and are the best model we have of how we understand it; symbolic AI, with hand-written rules, never managed it.

## Chomsky: Platonism

Noam Chomsky, with Ian Roberts and Jeffrey Watumull, wrote in the New York Times in 2023 ("The False Promise of ChatGPT") that these systems do statistical computation of the next word, not understanding. Their argument rests on **impossible languages**:

> "They learn possible and impossible languages with equal facility."

We only learn languages with a certain structure, **universal grammar**. Compare:

- **Human language:** *The cat does not eat the fish.* The rules follow the structure of the sentence.
- **Impossible language, made up:** *The cat eats the not fish.* Rule: "not" always goes after the fourth word. No child learns a language like this. (The fourth-word example is mine.)

For Chomsky, an LLM learns the impossible language too: so it lacks our grammar, and does not understand. It is statistics, not understanding. If you invented a nonsense language, it would "speak" it anyway.

## Impossible languages, put to the test

Kallini et al. ("Mission: Impossible Language Models", ACL 2024) put Chomsky's argument to the test. They built 15 impossible languages from English and trained GPT-2 models on each. Some examples, from easiest to hardest to learn:

| Language | Example | Learning |
| --- | --- | --- |
| Real language | the cat does not eat the fish | learns fast |
| Reversed sentences | fish the eat not does cat the | almost like the real one |
| Positional rules | the cat eats the not fish | more effort |
| Words shuffled at random | eat the fish cat not does the | the greatest effort |

The examples are mine, not the paper's sentences. The result: the models **learn the impossible languages worse than English**. So they are not indifferent to the structure of human languages: on this point, the test does not side with Chomsky.

The debate is wide open. For sure, these models prefer human languages to any other abstract linguistic structure. But this does not necessarily lead to understanding.

## Go deeper

- [Bender et al. · "On the Dangers of Stochastic Parrots" (FAccT 2021)](https://doi.org/10.1145/3442188.3445922)
- [Wei et al. · "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models" (NeurIPS 2022)](https://arxiv.org/abs/2201.11903)
- [Anthropic · "Effort", Claude API documentation](https://platform.claude.com/docs/en/build-with-claude/effort)
- [Chen et al. · "Do NOT Think That Much for 2+3=?" (ICML 2025)](https://arxiv.org/abs/2412.21187)
- [MYCIN · Stanford's expert system, about 600 rules (from 1972)](https://en.wikipedia.org/wiki/Mycin)
- [Hinton · Nobel Prize in Physics interview (2024)](https://www.nobelprize.org/prizes/physics/2024/hinton/interview/)
- [Chomsky, Roberts, Watumull · "The False Promise of ChatGPT", New York Times (2023)](https://www.nytimes.com/2023/03/08/opinion/noam-chomsky-chatgpt-ai.html)
- [Kallini et al. · "Mission: Impossible Language Models" (ACL 2024)](https://aclanthology.org/2024.acl-long.787)
