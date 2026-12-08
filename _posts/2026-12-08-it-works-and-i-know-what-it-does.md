---
title: "It Works and I Know What It Does"
date: 2026-12-08
author: Mauro Ghiani
category: AI
tags: [CargoCult, Epistemology, AIGeneratedCode, Testing, BlackBoxes]
excerpt: "An epistemological note on black boxes, cargo cult programming and AI-generated code"
---

*An epistemological note on black boxes, cargo cult programming and AI-generated code*

In 1974, Richard Feynman, the famous physicist, gave a talk about "**cargo cult science**".[^1] He described islanders in the Pacific who, after the war, when the Americans withdrew, built fake runways and control towers and waited for the planes to come back, since those planes had brought food and other goods to the island. They copied the form without understanding the mechanism. In programming, the term describes code that has been copied and kept because it works, by someone who has no idea why.

## 1. "It works" is a limited judgement

As Dijkstra put it: "Program testing can be used to show the presence of bugs, but never to show their absence."[^2] Saying that some code works always means this: given a few inputs, I can check whether the result is what I expected. The judgement rests on a specific, often narrow specification, not on all the circumstances in which the system will have to be reliable.

Bertrand Russell made the same point about induction in general: "The man who has fed the chicken every day throughout its life at last wrings its neck instead, showing that more refined views as to the uniformity of nature would have been useful to the chicken."[^3]

## 2. Understanding the mechanism is not necessary…

You don't need to know exactly why something works in order to know that it has worked. Nobody fully understands the compiler when they compile some C# code, and yet they use it. All we need is a **reliable verification process**.

## 3. …and it is not sufficient either

You can understand something about the world, or a piece of code, and still be wrong: the code can be wrong, and so can your picture of the world. Correctness and understanding are two different things. Understanding gives you a **view of the code from above**: where it will stop working, how it can fail, where it can go, and why you can stand behind it.

## 4. Stack Overflow: the problem already existed

Cargo cult programming precedes AI. Thousands of Stack Overflow snippets have been copied and pasted without being understood, and many of them have carried security flaws into real code.[^4] AI differs in degree, not in kind, and on four points:

- **There used to be a knower in the chain.** Someone who understood the snippet had written it, and votes and comments acted as review. You were trusting testimony, in Hardwig's sense.[^5] Generated code may never have been understood by anyone.
- **Adapting the code forced some understanding.** A snippet was generic, so you had to fit it into your own context. Generated code is already tailored to you, so that friction is gone.
- **Scale.** People used to copy ten lines. Now they copy whole modules.
- **Visibility.** Someone copying from Stack Overflow knew they were copying. Generated code looks like your own.

## 5. The contract

"I know what it does" and "I know how it does it" are both needed to understand how a piece of code is implemented or how a system works. You need to know how the system behaves and how it functions. Most of all, though, you need to know the **contract**: what binds the intention behind the system to its implementation. Without that, any attempt to understand it is empty.

---

## References

[^1]: R. P. Feynman, "Cargo Cult Science", Caltech commencement address, 1974.
[^2]: E. W. Dijkstra, *Notes on Structured Programming* (EWD249), 1970.
[^3]: B. Russell, *The Problems of Philosophy*, 1912, ch. VI "On Induction".
[^4]: F. Fischer et al., "Stack Overflow Considered Harmful? The Impact of Copy&Paste on Android Application Security", IEEE Symposium on Security and Privacy, 2017.
[^5]: J. Hardwig, "Epistemic Dependence", *The Journal of Philosophy*, 82(7), 1985.
