---
title: "The Berglas Effect: What the Math Can and Cannot Explain"
date: 2026-11-21
author: Mauro Ghiani
category: Odds
tags: [Probability, Magic, Combinatorics, Berglas, Modeling]
excerpt: "Any card at any number, without touching the deck. How far can probability explain David Berglas's famous trick, and where does the model only return what we put in?"
---

<!-- DRAFT. Pending: final title and excerpt. -->

Ask one spectator to name any card, and another to name any number from 1 to 52.
The magician then shows that the named card sits exactly at that number, in a
deck he holds in his hands. Magicians call this family of tricks ACAAN, *any card
at any number*. It exists in hundreds of variants, and almost all of them hide a
moment in which the performer touches the cards.

David Berglas, a British magician born in Germany in 1926, who left for England
as a child, is famous for a version in which the deck is reportedly not touched
after the choices are made. He is said to have performed it from 1953 for more
than half a century, in front of audiences that included Winston Churchill. The
effect took his name only in the 1980s, and some card magicians call it their
Holy Grail. The simplest explanation, a confederate in the audience, does not
hold: Berglas always denied it, nobody ever came forward, and magicians who saw
the trick alone with him say it worked on them too.

This article does not try to guess the method. It asks a narrower question: if
the deck is never touched, how often can one prepared deck succeed, or a few of
them, and what changes when the spectators do not choose at random? Along the way
it separates what mathematics proves from what the model only returns because we
put it in.

## 1. Deck Permutations and Baseline Probability

### The State Space: $$52!$$

A standard deck contains $$n = 52$$ distinct cards. The number of possible
arrangements is:

$$
52! = 52 \times 51 \times 50 \times \dots \times 1 \approx 8.0658 \times 10^{67}
$$

This is only the size of the space. The analysis below happens on a single
deck in a fixed order: all that matters is *where* each card sits.

### The Baseline: Fixed Order, Independent Choices, Counting from the Top

Fix the deck order, so that card $$c$$ sits at position $$p(c)$$. The spectator
names a card $$c$$ and a number $$k \in \{1,\dots,52\}$$, both uniform and
independent.

* A *specific* pair, such as the Queen of Hearts at $$25$$, has probability
  $$\frac{1}{52} \times \frac{1}{52} = \frac{1}{2\,704} \approx 0.037\%$$.

* But the effect succeeds for *any* pair with $$k = p(c)$$, and each card has
  exactly one such number:

$$
P = \sum_{c=1}^{52} \frac{1}{52}\cdot\frac{1}{52} = \frac{52}{2\,704} = \frac{1}{52} \approx 1.92\%
$$

Knowing the stack does not change this figure. It only tells the performer
which number would win.

### Checking the Theory: Empirical vs Theoretical Probability

The value $$\frac{1}{52}$$ is a *theoretical* probability: it comes from
counting ($$52$$ winning pairs out of $$2\,704$$) and it is exact for the model.
An *empirical* probability is what an experiment measures. Here the experiment
is a simulation: shuffle one deck, let a random card and a random number be
named, record whether the card sits at that number, repeat $$N$$ times, and
divide the hits by $$N$$.

![Empirical frequency of success against the number of simulated performances, settling on the theoretical value 1/52](/assets/images/berglas-empirical-vs-theoretical.svg)

*Figure 1. One simulated run (Python `random`, seed 2026), up to one million
performances. [Source code](/assets/code/berglas-empirical-vs-theoretical.py).*

Each row stops the same simulated run after $$N$$ performances. *Successes* counts
how many times the named card sat at the named number; the *observed frequency*
is successes divided by $$N$$; the *gap* is observed minus theory; the *typical
error* is the standard error described below. Gap and error are in percentage
points.

| Performances N | Successes | Observed frequency | Theory (1/52) | Gap (points) | Typical error (points) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | 1 | 1.000% | 1.923% | -0.923 | 1.373 |
| 1,000 | 17 | 1.700% | 1.923% | -0.223 | 0.434 |
| 10,000 | 183 | 1.830% | 1.923% | -0.093 | 0.137 |
| 100,000 | 1,839 | 1.839% | 1.923% | -0.084 | 0.043 |
| 1,000,000 | 19,308 | 1.931% | 1.923% | +0.008 | 0.014 |

The two numbers are not supposed to match exactly. The empirical value is an
estimate and carries sampling error, measured by the standard error
$$\sqrt{p(1-p)/N}$$ with $$p = \frac{1}{52}$$: about $$1.4$$ percentage points at
$$N = 100$$, only $$0.014$$ at $$N = 10^6$$. By the law of large numbers the
typical gap shrinks like $$1/\sqrt{N}$$: to make it ten times smaller you need a
hundred times more performances. That is why the line wanders for small $$N$$ and
then hugs the theoretical value, and why a run of $$100$$ performances (one hit
here, against $$1.9$$ expected) proves nothing.

The simulation does not prove the counting argument; it checks that it
describes the experiment. With card and number drawn independently, the
observed frequency lands on $$\frac{1}{52}$$, not on $$\frac{1}{2\,704}$$. The
latter is the probability of one *prespecified* pair: for the card that sits at
position $$25$$, the same million performances produced $$390$$ hits ($$0.039\%$$
against $$0.037\%$$ expected).

## 2. The Effect of Degrees of Freedom: Top/Bottom and At/After

In a live performance, the performer can decide **after** hearing the card and number whether to count from the top or from the bottom, and whether the named card falls *at position* $$k$$ or *after* $$k$$ *cards* ($$k+1$$).

A card at position $$p$$ from the top is simultaneously at position $$53 - p$$ from the bottom. Therefore, a single physical position $$p$$ covers up to **4 target numbers**:

$$
B(p) = \{p,\; p-1,\; 53-p,\; 52-p\} \cap \{1, \dots, 52\}
$$

| Allowed Counting Rules | Covered numbers per card | Success probability (independent, uniform choices) |
| :--- | :--- | :--- |
| Top only (exact) | $$1$$ ($$p$$) | $$\frac{1}{52} \approx 1.92\%$$ |
| Top **or** Bottom (exact) | $$2$$ ($$p,\; 53-p$$) | $$\frac{2}{52} \approx 3.85\%$$ |
| Top/Bottom + "At/After" | up to $$4$$ ($$p-1,\; p,\; 52-p,\; 53-p$$) | up to $$\frac{4}{52} \approx 7.69\%$$ |

$$7.69\%$$ is therefore the ceiling for a single deck whenever card and number
are chosen independently and uniformly, whatever the performer knows about
the deck.

## 3. The "Zero-Contact" Constraint (Pure *Hands-Off*)

If the performer **never touches the deck**, the physical state of the deck is a deterministic constant. To surpass the single-deck ceiling of $$7.69\%$$, three levers are exploited:

1. **Breaking Independence (Sequential Conditioning):** The card is named before the number. Knowing its position $$p(c)$$ via a memorized *stack*, the performer knows the 4 target numbers and verbally steers the spectator's number choice toward one of them.

2. **Multiple Outs:** Using several decks arranged in complementary ways and selecting the winning deck via *equivoque* (binary decision tree).

3. **Optimization on Human Biases:** Mapping the most frequently named cards to the most frequently named numbers.

### When Two Target Sets Overlap

For $$p \ne q$$, the sets $$B(p)$$ and $$B(q)$$ are disjoint exactly when

$$
|p - q| \ge 2 \quad\text{and}\quad p + q \notin \{52, 53, 54\}
$$

The first condition keeps the "at/after" pairs apart; the second keeps a
position from colliding with the mirror image of another.

### Analysis with 3 Complementary Decks

Take three decks $$M_1, M_2, M_3$$ such that, for every card $$c$$, the target
sets $$B_1(c), B_2(c), B_3(c)$$ are pairwise disjoint.

* **Covered numbers per card:** at most $$3 \times 4 = 12$$ out of $$52$$.

* **Upper bound:** $$\frac{12}{52} = \frac{3}{13} \approx 23.08\%$$ when cards are
  named uniformly, whatever the distribution of the spectator's number.

* **Exact value for uniform numbers:** the positions $$1, 26, 27, 52$$ have only
  $$3$$ targets, so the target counts add up to $$204$$ per deck, not $$208$$:
  $$\frac{3 \times 204}{52 \times 52} = \frac{612}{2\,704} \approx 22.63\%$$.

* **Attainable:** such an arrangement exists, but not with cyclic cuts of one
  stack: the best of those reaches $$21.75\%$$. Whether bias can push the figure
  higher is the subject of Section 5.

#### Touchless Selection (*Equivoque* with 3 Decks)

Assuming the winning deck is $$M_2$$:

1. *"Point to two of these three decks."*

   * If the spectator points to $$M_1$$ and $$M_3$$: eliminate both; $$M_2$$ remains.

   * If the spectator points to $$M_2$$ and another (e.g., $$M_1$$): eliminate $$M_3$$ and proceed to step 2 with $$\{M_1, M_2\}$$.

2. *"Touch one of these two."*

   * If they touch $$M_2$$: have them use it to count.

   * If they touch $$M_1$$: set it aside and use $$M_2$$.

## 4. Maximum Number of Decks with Disjoint Target Sets

Because $$B(53-p) = B(p)$$, positions $$p$$ and $$53-p$$ have the same target
set, so it is enough to look at the first half of the deck,
$$p \in \{1, \dots, 26\}$$:

* For $$p = 1$$: $$B(1) = \{1, 51, 52\}$$ ($$3$$ numbers).
* For $$2 \le p \le 25$$: $$\lvert B(p) \rvert = 4$$ numbers.
* For $$p = 26$$: $$B(26) = \{25, 26, 27\}$$ ($$3$$ numbers).

By the overlap condition of Section 3, two of these sets intersect only when
the positions are consecutive: $$B(p) \cap B(q) = \varnothing$$ if and only if
$$\lvert p - q \rvert \ge 2$$. The $$26$$ sets form a path, each meeting only its two
neighbours, so a family of pairwise disjoint sets can use at most every other
position:

$$
M_{\max} = \left\lceil \frac{26}{2} \right\rceil = 13 \text{ decks}
$$

There are $$14$$ such families of $$13$$. Two of them are the best:

* **Odd positions:** $$p \in \{1, 3, 5, \dots, 25\}$$ covers $$51$$ numbers; only
  $$26$$ is excluded.
* **Even positions:** $$p \in \{2, 4, 6, \dots, 26\}$$ covers $$51$$ numbers; only
  $$52$$ is excluded.

The other twelve switch from odd to even once and cover $$50$$ numbers, because
they contain both three-element sets $$B(1)$$ and $$B(26)$$.

The bound is attained by real decks. Let $$26$$ cards follow the odd family and
the other $$26$$ the even one, each rotating through its $$13$$ position classes
from deck to deck, with the two cards of a class sitting at $$p$$ and $$53-p$$.
Every deck is then a permutation of the $$52$$ positions and every card has $$51$$
numbers covered: $$\frac{51}{52} \approx 98.08\%$$ for a uniform number, which
equals the ceiling $$\frac{13 \times 204}{52 \times 52}$$ and cannot be beaten.

## 5. What Bias Can and Cannot Add

Model the spectators with a distribution $$f_C$$ over the cards and $$f_K$$ over
the numbers. With $$M$$ decks, and the winning deck chosen after card and number
are named, the success probability is

$$
P(M) = \sum_{c=1}^{52} f_C(c) \sum_{k \in \bigcup_{j=1}^{M} B_j(c)} f_K(k)
$$

### Bias on Numbers Alone Adds Nothing

Each deck is a permutation, so as $$c$$ runs over the cards, the position
$$p_j(c)$$ runs over all positions exactly once. If cards are named uniformly:

$$
P(M) \le \frac{1}{52} \sum_{j=1}^{M} \sum_{p=1}^{52} f_K\big(B(p)\big)
= \frac{M}{52} \sum_{k=1}^{52} n(k)\, f_K(k) \le \frac{4M}{52}
$$

where $$n(k)$$, the number of positions whose target set contains $$k$$, is at
most $$4$$. Peaks in the number distribution make some positions more valuable
than others, but every deck must fill all $$52$$ positions, so the average over
the cards cannot improve: the ceiling is $$\frac{4M}{52}$$, which is $$38.5\%$$ for
five decks, whatever the numbers people prefer.

### Bias on Cards Is What Can Add Something

A card that is named more often deserves a position whose targets carry more
weight. Two projections follow. Both assume that ten popular cards make up
$$40\%$$ of the choices and that the other $$42$$ share the rest; they differ in
the numbers. In projection A the numbers follow a bell centered on $$26$$, mixed
half and half with the uniform distribution. In projection B people favor certain
numbers: $$60\%$$ of the probability sits on twelve of them (the $$7$$ alone gets
$$20\%$$) and the rest is spread uniformly over all $$52$$. Neither is measured
data (see the end of this section). Each deck is assigned optimally given the
previous ones, so the values are lower bounds. Each cell is the success
probability of the effect with $$M$$ decks. The columns differ in which cards the
spectators name: every card equally often, ten popular cards making up $$40\%$$ of
the choices, or the same card every time, which is the ceiling for any card
distribution.

**Projection A: a bell on the numbers**

| Decks M | Every card equally likely | 10 popular cards (40% of choices) | Same card every time (ceiling) |
| ---: | ---: | ---: | ---: |
| 1 | 7.5% | 8.7% | 12.6% |
| 3 | 22.6% | 25.7% | 35.9% |
| 5 | 37.7% | 41.7% | 55.0% |
| 8 | 60.3% | 63.5% | 75.7% |

**Projection B: favorite numbers**

| Decks M | Every card equally likely | 10 popular cards (40% of choices) | Same card every time (ceiling) |
| ---: | ---: | ---: | ---: |
| 1 | 7.6% | 9.3% | 23.1% |
| 3 | 22.9% | 27.0% | 39.2% |
| 5 | 38.2% | 42.1% | 53.4% |
| 8 | 61.1% | 64.5% | 74.6% |

*Both tables are computed by [this script](/assets/code/berglas-bias-decks.py).*

Even if the spectator named the same card every time, five decks would give at
most $$55\%$$ under either projection. With ten popular cards, the gain over
uniform cards is about four points in both.

### No Knee at Four or Five Decks

Each extra deck adds about $$7.5$$ points with uniform cards, and between $$9.3$$
and $$7.5$$ with popular cards over the first five, in both projections. The
model produces no optimal number of decks: the real limit is how many decks a
performer can carry and handle.

### What Real Choices Look Like

Choices are far from uniform, but I know of no published distribution for a
card together with a number from $$1$$ to $$52$$. The closest evidence is about
numbers: each row below is a question put to a group of people, and what they
chose. The first five rows come from
[Kubovy and Psotka (1976)](https://gwern.net/doc/psychology/cognitive-bias/1976-kubovy.pdf),
the last two from [Data Colada](https://datacolada.org/5) (2013).

| Question | Who answered | Result |
| :--- | :--- | :--- |
| First number that comes to mind, from 0 to 9 | 1,770 people in 13 groups (Yale passersby and earlier studies, one in England) | 28.4% said 7 |
| First number that comes to mind, from 6 to 15 | 237 Yale undergraduates | 17.3% said 7 |
| First number that comes to mind, from 0 to 9, with 7 given as an example | 319 Yale undergraduates | 16.6% said 7 |
| A number from 20 to 29 | 166 undergraduates | 27.7% said 27 |
| A number from 70 to 79 | 139 undergraduates | 15.5% said 77 |
| A "random" number from 1 to 100 | not stated | average 46.9 (a uniform choice would average 50.5) |
| A favorite number from 1 to 100 | not stated | average 30.7; 7, 13, 42 and 69 are among the favorites |

The preference for 7 depends on the range offered: it falls from $$28.4\%$$ to
$$17.3\%$$ when the range is 6 to 15. For cards there are only informal tallies,
mostly of forced cards. None of this is a representative sample of the people who
watch a card trick, and none asks our question (a digit, or a number up to
$$100$$), so it shows that choices are not uniform, not what the distribution is
for such an audience.

Projection B is inspired by these findings, not calibrated to them. The two
projections differ little where the first subsection predicts: the uniform-card
columns agree within $$0.8$$ points and the popular-card columns within $$1.3$$.
The last column is more sensitive for a single deck ($$23.1\%$$ against
$$12.6\%$$, because much of the weight sits on the $$7$$), but the two stay within
$$3.3$$ points from three decks on. The tables are therefore a bracket, not a
forecast: the first column is the floor, the last the ceiling for each set of
numbers, and a real audience falls in between.

> **A miss with three decks.** For a *New York Times* article in 2021, the
> reporter David Segal visited the magician David Berglas at his home in North
> London. Segal named the seven of diamonds and the number 44. Berglas pointed to
> a drawer holding three decks in their boxes, had Segal choose one, and warned
> that he might be off by two. The seven of diamonds turned out to be the 43rd
> card. Berglas calmly said he was one off, and that one off is not close
> enough. Segal found the near miss more puzzling than a hit: it suggests the
> effect is not an automatic mechanism but something closer to archery, which can
> miss the bull's-eye.
>
> *Summarized from
> [David Segal's article](https://nzherald.co.nz/lifestyle/the-mystery-of-magics-greatest-card-trick/RQWKVPOLISQWV7A25JFMGNLWSQ)
> (New York Times, reprinted by the New Zealand Herald) and from
> [Il Post](https://www.ilpost.it/2021/05/26/david-berglas-illusionista-carte/),
> in Italian.*

Three decks are the case of Section 3, where the ceiling for uniformly chosen
cards and numbers is about $$23\%$$, so by that arithmetic a miss is the likely
outcome. What Berglas actually did, nobody knows: Richard Kaufman, who wrote a
book on the effect, argues that he combined several methods and improvised.

## 6. Memorizing the Decks: One Order or Many?

Sections 3 to 5 took the decks as given, but the performer has to build them
and memorize them. This section asks how many different orders of the deck he
must memorize, and what he gives up by memorizing fewer. The short answer: one
order is enough to obtain all the decks by cutting it, at the price of about
three points of success probability with five decks.

The constraint is that every deck is a permutation of the $$52$$ positions: a
position holds one card. Two ways to build $$M$$ decks follow from that.

**One stack, cyclic cuts.** Memorize a single order, where card $$c$$ sits at
$$s(c)$$, and obtain deck $$j$$ by cutting it by $$\Delta_j$$ positions:

$$
p_j(c) = \big(s(c) + \Delta_j\big) \bmod 52 + 1
$$

A cut is a bijection, so no two cards collide, and the performer memorizes one
$$52$$-card order plus $$M$$ offsets. The price is that the offsets are the same
for every card, so for some cards two target sets overlap or reach the extremes.
For five decks the offsets $$0, 7, 10, 14, 16$$ reach $$34.76\%$$ on average, and an
exhaustive search shows that no offsets do better ($$0, 2, 4, 6, 8$$ do just as
well). Yet only $$28$$ of the $$52$$ cards get five pairwise disjoint target sets:
the others lose a little to overlaps.

**Independent stacks.** Give every card positions whose target sets never
overlap, as in the rotation of Section 4. The ceiling $$\frac{204\,M}{52^2}$$ is
then reached for every $$M \le 13$$, but the performer must memorize $$M$$ different
orders.

Each cell is the success probability of the effect with $$M$$ decks. The last
column is the difference between the two before it, in percentage points: what
the performer loses by memorizing one order instead of $$M$$.

| Decks M | One memorized order (cuts) | M different orders | Lost with one order (points) |
| ---: | ---: | ---: | ---: |
| 2 | 14.79% | 15.09% | 0.30 points |
| 3 | 21.75% | 22.63% | 0.89 points |
| 4 | 28.40% | 30.18% | 1.78 points |
| 5 | 34.76% | 37.72% | 2.96 points |

*Every card, and every number from 1 to 52, is equally likely to be named by
the spectators. Computed by
[this script](/assets/code/berglas-cyclic-cuts.py).*

With five decks, memorizing one order instead of five costs about three points
of success probability: a trade between memory and coverage, not a way to reach
any particular percentage.

## 7. What the Model Returns

If the deck is never touched and the spectators choose cards and numbers
uniformly and independently, arithmetic alone sets the ceiling: $$7.69\%$$ for
one deck, about $$23\%$$ for three, and, with thirteen decks arranged with care,
$$51$$ numbers out of $$52$$ for every card. No amount of practice moves that
ceiling, so a miss with three decks, like Segal's, is the expected outcome and
not an anomaly.

Everything above the ceiling comes from assumptions. With cards chosen uniformly,
no distribution of numbers can lift three decks above $$23.08\%$$. The larger
gains in Section 5 appear only when the cards are not chosen uniformly, and those
distributions are illustrations, not measurements. Whether Berglas's spectators
chose that way, or were guided to, is a question about people and not about
permutations, which is where Kaufman's improvisation lives.

It is the lesson of
[the captain's age](/articles/captains-age-statistical-model/) again: the model
returns whatever the analyst puts in. There the answer of $$50$$ came from where
the thresholds were placed. Here the probability of the trick comes from how the
audience is assumed to choose. Probability can tell us how much of a trick it
cannot explain, but not what explains the rest.
