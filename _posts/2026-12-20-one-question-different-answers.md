---
title: "One question, different answers?"
date: 2026-12-20
author: Mauro Ghiani
category: AI
tags: [LLM, Temperature, Sampling, Softmax, Entropy, Claude]
excerpt: "Press regenerate and the answer changes: the model has not changed its mind, it rolled a loaded die. What temperature does, and why even temperature 0 can vary"
---

Everybody knows it: if you ask a chatbot something and press "regenerate", a different answer comes out. Sometimes it even reaches the opposite conclusion. The most common reactions are: "Well, it's a bug." "Maybe it changed its mind." "Hey, it's messing with me."

The tendency to anthropomorphize this behavior leads people to see it this way: the model gets the same question again, remembers its previous answer, thinks it over, maybe more deeply, then changes its mind and writes something different, like a person would. Well, that's not what happens.

## A loaded die

A language model writes one token at a time. At each step, it computes a probability for every possible next token. Take the sentence *"The cat does not jump because it is …"*. We have different words that could complete this sentence. For instance, see these example percentages:

| Token | Probability |
|---|---|
| tired | 51% |
| lazy | 25% |
| hurt | 14% |
| old | 10% |

The problem is that the model does not always pick the first one. It draws at random, weighted by these probabilities, like a loaded die where "tired" comes out 51 times in 100 and "lazy" 25. Ask the same question three times and you might get:

1. The cat does not jump because it is **tired**
2. The cat does not jump because it is **lazy** ← not the most likely
3. The cat does not jump because it is **tired**

When you regenerate, at some point a different word comes out, and from there the whole sentence takes another path. The model does not remember the previous answer and does not change its mind: it repeats the same computation, with a different draw.

## Why at random?

The model, with its embeddings and attention, is always the same. So, given the same text, it computes the same probabilities. The choice of the token comes afterwards, in a small piece of code outside the model. The probabilities never change: it's the service that decides how to choose. Now, there are two paths.

**First, temperature 0: always the first.** You ask a small model to invent a name for a cat three times, and you get the same token three times. Same question, same answer. This means that we get flat texts that tend to repeat in loops (Holtzman et al. measured it in 2020). That's the price of choosing temperature 0.

**Second, temperature equal to 1, meaning at random.** The same question gives different names: *Nina Escapist*, *Eagle Protean*, *Xigan…*. These are real names produced by Qwen2.5-0.5B in a test at temperature 1. That's more variety and more natural text. But the price is that, by also choosing tokens with small probabilities, it sometimes gives wrong answers.

Normally, chatbots choose a temperature higher than 0. The model computes the same probabilities every time, so the randomness has to come from outside, in the step that picks the token (the decoding). And once a different token comes out at this step, the model goes on from there, with that token in its context, and a different output comes out.

## Temperature

So temperature is a number that decides how the die works. It divides all the scores by the same number before they become probabilities. The percentages change, the order does not. Here are the same four candidates at three temperatures:

| Token | T 0.5 | T 1 | T 1.5 |
|---|---|---|---|
| tired | 73% | 51% | 42% |
| lazy | 18% | 25% | 26% |
| hurt | 6% | 14% | 18% |
| old | 3% | 10% | 14% |

Chatbot apps usually run at a temperature around 1, which is why every answer is different.

## Hotter, more disorder

The name temperature is not a coincidence. The formula that outputs the probabilities, softmax, is the same one Boltzmann derived in 1868 for gas molecules, and temperature plays the same role. If it's cold, the molecules stay ordered and still, like in a crystal. When the temperature is 0, the first token always comes out: zero entropy. If we heat it up and the molecules start to jiggle, move and tremble, and some escape from the flask, the distribution flattens, entropy rises, and the rare tokens that are left in the tail start coming out.

Shannon's entropy measures how uncertain the choice is. Over our four candidates (2 bits at most):

| Temperature | Entropy | Note |
|---|---|---|
| 0 | 0 bits | always the first |
| 0.5 | 1.17 bits | |
| 1 | 1.72 bits | |
| 1.5 | 1.87 bits | almost even |

Two points. First, heating does not change the ranking. The most probable token stays the most probable, since the model doesn't know anything different. It just changes how often the others come out. Second, the change of state shows up in the whole text, in a bunch of tokens, not in a single step. At each token, the probabilities change gradually, but, as Nakaishi, Nishikawa and Hukushima (2024) showed, GPT-2's text has a real phase transition at a critical temperature: below it the text is repetitive, above it incoherent, and right at that point it has the statistics of natural language.

## The die in the browser

We can do a simple experiment with a small model that runs in a browser, in the [Temperature Lab](/lab/browser-llm-bench/temperature.html). Same question, same model ("Invent a name for a cat. Answer with just the name."): only the temperature changes. At 0, press Answer twice and you get the same name. At 1, a different name every time.

Push it further: SmolLM2-360M at temperature 1.5 produces noise ("hed can v … intervene"). Almost every token was not the most likely one. The first token's top candidate has barely 3%, and the token actually drawn less than 0.1%: the distribution is so flat that the tail of thousands of rare tokens wins, and from there the text goes off track. That's why temperature is not raised at random, and why apps cut the tail (top-p: they keep only the tokens that together make 90-95% of the probability).

## And in Claude?

In recent Claude models, you cannot change the temperature. From Opus 4.7, and in the 5 models, the API returns an error if you send any temperature other than the default. Even before, with extended reasoning on, temperature had to stay at 1.

To steer the answers, Anthropic recommends working on the prompt. It is not the same thing, but you can get something similar by changing the effort, that is, how much the model reasons.

## Even at temperature 0

There is a very interesting twist in the temperature issue. If we have to be faithful to what we said before, if we set the temperature to 0, we should always get the same answer. Theoretically, we do, but not when the model is served online. So, for instance, when you call an agent that is running on a shared GPU architecture, the answer can change. Thinking Machines did a very simple experiment: they sent the same question, "Tell me about Richard Feynman", 1,000 times to Qwen3-235B at temperature 0, and got 80 different answers. All of them were identical for the first 102 tokens. But at token 103, Feynman's birthplace, 992 said "Queens, New York" and 8 said "New York City": two answers that are both reasonable, and that the model probably rated almost equally.

The reason is the shared GPU. The server batches your request together with other users' requests. To choose each word, the model does billions of multiplications and additions, and depending on how many requests are in the batch, the GPU adds them in a different order. With computer numbers, the order of the additions changes the last digit, very slightly: enough to flip the most likely token when two candidates are almost tied.

It is not a race condition, that is, it does not depend on which operation happens to come first: with the same batch the result is always the same. It is the size of the batch that changes the order of the additions. With computations made independent of the batch, the 1,000 answers come out identical. Atil et al. measured the same phenomenon on five models and eight tasks.

The variability comes not from the model, but from how the service is built to serve many users at once.

## What to take away

**It doesn't change its mind: it rolls a loaded die.**

1. At each token it draws at random, weighted by the probabilities.
2. Temperature decides how much, as in gases: low, order; high, disorder.
3. Recent Claude models drop temperature: you set how much they reason.
4. Even at temperature 0, online services can vary: the maths depends on others.

For repeatable answers, for example in a test or an automated process, lower the temperature. For ideas and creative texts, raise it. And even at 0, it's better not to count on online services being perfectly identical.

## Go deeper

- [Holtzman et al. · "The Curious Case of Neural Text Degeneration" (ICLR 2020)](https://arxiv.org/abs/1904.09751)
- [Shannon · "A Mathematical Theory of Communication" (1948): entropy](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)
- [Nakaishi, Nishikawa, Hukushima · the phase transition in GPT-2's text (2024)](https://arxiv.org/abs/2406.05335)
- [Anthropic · "What's new in Claude Opus 4.7": no more temperature](https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-7)
- [Thinking Machines · "Defeating Nondeterminism in LLM Inference" (2025)](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)
- [Atil et al. · "Non-Determinism of 'Deterministic' LLM Settings" (2024)](https://arxiv.org/abs/2408.04667)
