---
title: "Half-truths about prompting"
date: 2026-12-25
author: Mauro Ghiani
category: AI
tags: [LLM, Prompting, Politeness, Role Prompting, Context, Specification]
excerpt: "Does saying “please” help? Does “you are a senior architect” help? What the studies say about the folk wisdom of prompting, and what really makes the difference"
---

There are a few universal truths. One is that you don't choose your parents. You don't choose the place where you are born. All the other things are conveyed to us, and sometimes, when they face the test of truth in adult age, we find out that they are just rumors, just something not true at all. Does being polite help us in dealing with people? Is this a golden rule? Does thinking that we are someone help us to be that someone? All these false or shaky truths come up when we talk to agents, since **they share our biases**, since they learned from what we have written. Let's see if all these sayings help us with the agents themselves, or if we are after false ideas.

## Does “please” help?

The most common reactions to a “please” or a “thank you”, when we talk to agents, come from a piece of folk wisdom: when you are kind to others, they are “forced” to be kind to you, and maybe to put more effort into the answer. If we treat others badly, we can't expect them to give us a hand. Clearly, this is an **anthropomorphic view** of how these agents work. The flow we imagine is this: there is a “please” in the prompt, the agent feels respected, it tries harder, and the answer is better.

Unfortunately, the facts are far from this slightly naive view. The studies, the empirical reality we can start from, **don't all point in the same direction**. For one, [rudeness makes the answers worse](https://arxiv.org/abs/2402.14531); for another, [it makes them better](https://arxiv.org/abs/2510.04950); for a third, [courtesy helps, but not in every language, nor with every model](https://arxiv.org/abs/2604.16275); for a fourth, [tone hardly matters overall](https://arxiv.org/abs/2512.12812).

A “thank you” certainly has a cost. There is a general piece of advice going around: don't say “please” or “thank you”, because you are wasting electricity. This is **a sort of myth**. Two more words, in a context that can hold a million tokens, have [a negligible cost](https://techxplore.com/news/2026-01-adding-chatgpt-prompts-energy.html). A “thank you” sent on its own is another matter: it calls for a new answer, so the model rereads everything and replies.

In April 2025 a user on X wondered how much money OpenAI had lost in electricity because people say “please” and “thank you” to its models. Sam Altman replied:

> “tens of millions of dollars well spent—you never know”
> 
> [Sam Altman on X, 16 April 2025](https://x.com/sama/status/1912646035979239430)

For Altman, **courtesy costs, but it is worth it**. For Elon Musk the question is, we could say, more theoretical: [“Torturing a superintelligence is probably not a good idea. It might want to get revenge.”](https://www.thenews.com.pk/latest/1419642-can-ai-be-tortured-elon-musk-weighs-in-feels-like-a-person-with-gun-to-their-head) Take the idea to its end: sooner or later the superintelligence takes power, and whoever made artificial intelligences suffer has to pay for it. So it is always better to be cautious. It is a bit like Pascal's wager: it pays to believe in God, because if you believe and God doesn't exist, nothing happens, but if God does exist, you have made the right bet. Some people are already betting: [67% of Americans who use AI say they are polite to it](https://www.govtech.com/question-of-the-day/how-many-people-are-polite-to-ai-in-case-of-a-robot-uprising), and 12% of those do it for fear of a robot uprising.

From a strictly technical point of view, **adding a token just waters down the soup**. There are more tokens in the attention matrix, and that doesn't go in the direction of efficiency. The answer doesn't become more effective; its tone changes a little. Statistically, it is not very relevant.

What is relevant is not so much the single prompt as **the reasoning tag**: the fact that a model has been trained to reason, one step after another, with a special tag, such as [`/think` in Qwen3](https://arxiv.org/abs/2505.09388). There you really do gain something, because the model works through the problem step by step. But that doesn't come from a single word.

## Does “you are someone” help?

Giving the agent a role has been sold as a sort of holy grail, above all in software development: you are a senior architect, and the answers get better. But of [162 roles put to the test](https://aclanthology.org/2024.findings-emnlp.888/), **not one did significantly better than no role at all**. And a model told to be a developer who follows best practices wrote code that was [a little cleaner, and a little less correct](https://arxiv.org/abs/2412.20545).

**A role seems to change how the work looks more easily than whether it is right.** The word “architect” says nothing about the system, its constraints, or what a good answer looks like. It leaves the agent to guess, and guessing is what we wanted to avoid.

The idea of the powerful prompt, the prompt that solves everything, is a sort of **magical thinking**. The right phrase fixes it all. YouTube is full of videos and tutorials like that: this phrase changes everything! A typical example is “don't make mistakes”, which we know makes no sense, since **these models are stochastic**.

What really makes the difference is **the specification**: the goal, the constraints, examples, the answer you want. It is **the context**: documents and data that fit the question. It is **the structure of the tasks**, the user stories and the features, if we are developing software. And, more in general, it is **the harness, the governance**: reviews, running tests, using control tools. **It is never the right phrase that makes the difference.** It is always the governance, the way the tasks are managed.

You don't choose your parents, nor the truths they hand down to you. But you can choose **which ones to put to the test**, and how clearly you ask for what you need.
