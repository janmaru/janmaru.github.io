---
title: "An LLM in your browser"
date: 2026-12-19
author: Mauro Ghiani
category: AI
tags: [LLM, Transformers.js, WebAssembly, WebGPU, Embeddings, Qwen]
excerpt: "A small language model fits in a web page: no server, no API key. How it runs, what a benchmark shows, and a model that searches by meaning"
---

Most people think a language model needs a data center. A big one, with GPUs, an API key and a monthly bill. For the giants, that's true. But a small model fits in a web page: it downloads once, stays in the browser and answers without any server. No API key, no account, and the prompt never leaves your computer.

It's not magic, and it's not ChatGPT either. These models are small, from 360 million to 0.6 billion parameters, and they make mistakes. That's exactly what makes them interesting: you can watch them work, token by token, on your own machine.

## The smallest example

This is all you need. One HTML file, one import, no build step:

```html
<script type="module">
import { AutoTokenizer, AutoModelForCausalLM } from 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1';

const repo = 'onnx-community/Qwen2.5-0.5B-Instruct';
const tokenizer = await AutoTokenizer.from_pretrained(repo);
const model = await AutoModelForCausalLM.from_pretrained(repo, { dtype: 'q4f16', device: 'wasm' });

const prompt = tokenizer.apply_chat_template(
  [{ role: 'user', content: "How many r's are in strawberry?" }],
  { tokenize: false, add_generation_prompt: true });
const inputs = tokenizer(prompt);
const output = await model.generate({ ...inputs, max_new_tokens: 64, do_sample: false });

const answer = output.slice(null, [inputs.input_ids.dims.at(-1), null]);  // only the new tokens
console.log(tokenizer.batch_decode(answer, { skip_special_tokens: true })[0]);
</script>
```

The answer: *The number of "r"s in the word "strawberry" is 2.* Wrong, of course, and for the reason explained in [How many r's in strawberry?](https://janmaru.github.io/articles/how-many-rs-in-strawberry/). But it runs entirely in your browser. You can try it here: [example.html](/lab/browser-llm-bench/example.html).

What each line does:

1. **The import.** [Transformers.js](https://huggingface.co/docs/transformers.js) is the JavaScript version of Hugging Face's Transformers library. It loads from a CDN, so there is nothing to install.
2. **The tokenizer.** It turns text into token numbers and back. Every model family has its own.
3. **The model.** `from_pretrained` downloads the weights from Hugging Face the first time, and reads them from the browser cache after that.
4. **The chat template.** A chat model expects the conversation in its own format, with special tokens marking where the question ends. `apply_chat_template` writes it for you.
5. **`generate`.** It produces one token at a time until the model writes its end token or reaches `max_new_tokens`. `do_sample: false` means it always takes the most likely token, so the answer is the same every time.
6. **The decode.** The output contains the prompt too: you cut it away and turn the new tokens back into text.

## The two choices that matter

**`dtype`: how heavy the weights are.** Each weight is a number, and you can store it with more or fewer bits. `q4f16` (4 bits, with 16-bit parts) is the lightest: Qwen2.5-0.5B is about 480 MB. `q8` is heavier and more precise, `fp32` is the original and far too big for a web page. Fewer bits, smaller download, a bit less quality.

**`device`: where the math runs.** `wasm` runs on the CPU and works in every modern browser. `webgpu` runs on the graphics card and is much faster, but needs a recent browser and a GPU that supports it. If the GPU has no 16-bit support, use `q4` instead of `q4f16`.

## Where the model goes

After the first download the weights stay in the browser's Cache Storage, under `transformers-cache`. In Chrome you can see them in DevTools → Application → Cache storage. The second time, the page starts at once and works offline.

Two things to know:

- **The cache is per site.** A model downloaded by one site is downloaded again by another.
- **It doesn't work from `file://`.** Double-clicking the HTML file is not enough: the cache and WebGPU need the page to come from a web server. GitHub Pages is fine; on your computer, `python3 -m http.server` in the folder is enough.

## Which models

Not every model on Hugging Face runs in the browser: it needs ONNX weights, the format Transformers.js reads. The [onnx-community](https://huggingface.co/onnx-community) organization publishes many of them already converted. The ones used here:

| Model | Parameters | Weights (q4f16) | Notes |
| --- | --- | --- | --- |
| SmolLM2-360M-Instruct | 360 M | about 275 MB | the smallest that still answers |
| Qwen2.5-0.5B-Instruct | 0.5 B | about 480 MB | the one of the strawberry article |
| Qwen3-0.6B | 0.6 B | about 570 MB | can reason before answering |

## The benchmark

To compare them, I wrote a small benchmark: [Browser LLM Bench](/lab/browser-llm-bench/index.html). Same four questions for every model, same settings, answers checked automatically:

1. How many r's are in strawberry? (3)
2. What is 17 × 24? (408)
3. All bloops are razzies and all razzies are lazzies. Are all bloops lazzies? (yes)
4. What is the capital of Australia? (Canberra)

It measures the size of the download, the time to load the model, the time to the first token and the tokens per second. At the top it shows the machine it ran on, because the numbers change a lot from one computer to another.

A first run on a small cloud VM (2 CPU cores, no GPU, WASM), with SmolLM2-360M only: 275 MB, loaded in 8.6 seconds, about one token per second, 2 right answers out of 4. It says strawberry has 2 r's, and that 17 × 24 is 392. It knows Canberra.

Run it on your computer: your numbers are the interesting ones.

## What went wrong, and how we fixed it

The first version of the benchmark worked on my test machine. On a real PC, running all the models one after the other, it had three problems.

**1. The page froze.** While the model was downloading and answering, the page stopped responding: no scrolling, no clicks, the status stuck. Then it moved again. The reason: JavaScript in a page runs on one thread, the same one that draws the page. While the model computes a token, the browser can't redraw anything.

The fix is a **Web Worker**: a second thread, with no access to the page, that runs the model and sends messages back. The page only receives them and updates the table.

```js
// page
const worker = new Worker(new URL('worker.js', import.meta.url), { type: 'module' });
worker.onmessage = ({ data }) => { /* status, answers, errors: update the page */ };
worker.postMessage({ repo, dtype, device, questions });

// worker.js
self.onmessage = async ({ data: job }) => {
  const { AutoTokenizer, AutoModelForCausalLM } = await import('https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1');
  // load the model and answer the questions, as in the smallest example
  self.postMessage({ type: 'answer', text });
};
```

**2. The page went white, and the results were gone.** Sometimes, moving from one model to the next, the page went blank and all the results disappeared. A frozen page keeps its data; a white page with nothing left means the browser closed the tab and reloaded it. The most likely cause is memory: every model takes hundreds of MB of RAM, and freeing a model inside the page doesn't always give the memory back at once.

Two fixes. Each model runs in **its own worker, terminated when the model is done**: closing the worker frees its memory for sure. And the results are **saved in the browser** (`localStorage`) after every model: if the tab crashes anyway, the table comes back on reload.

**3. The same work, again and again.** Every run measured every model from scratch, even the ones already measured with the same settings. Two caches now:

- **The weights** stay in the browser's Cache Storage, as in every Transformers.js page: downloaded once.
- **The results** are saved with a key made of model, device, weight format and token limits. A model already measured with the same settings is not computed again: the table shows it as *saved*. «Clear saved results» empties the cache, to measure everything again.

## Reasoning, on and off

Qwen3 can think before it answers: it writes its reasoning between `<think>` and `</think>`, then the answer. With Transformers.js you switch it with one option of the chat template:

```js
tokenizer.apply_chat_template(messages, { tokenize: false, add_generation_prompt: true, enable_thinking: true });
```

Reasoning is not free. It's more tokens, generated before the answer, and on a CPU every token costs time. The benchmark runs Qwen3 both ways, so you can see what you get for those tokens.

## Not only LLMs: search by meaning

An LLM is not the only transformer that fits in a browser. An embedding model is a different kind: it doesn't write anything. You give it a sentence, it gives you back a vector, a list of numbers. Sentences with a similar meaning get vectors that point in a similar direction.

The LLM is a decoder: it generates text, one token at a time. The embedding model is an encoder, like BERT: it reads the whole sentence at once and returns one vector. Same family, different job.

That's enough to search by meaning instead of by word:

```js
import { pipeline } from 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1';

const embed = await pipeline('feature-extraction', 'Xenova/paraphrase-multilingual-MiniLM-L12-v2', { dtype: 'q8', device: 'wasm' });
const vectors = (await embed(sentences, { pooling: 'mean', normalize: true })).tolist();  // 384 numbers per sentence
const [q] = (await embed(['car'], { pooling: 'mean', normalize: true })).tolist();

const score = (v) => v.reduce((s, x, i) => s + x * q[i], 0);  // normalized vectors: cosine = dot product
const ranked = sentences.map((text, i) => ({ text, score: score(vectors[i]) })).sort((a, b) => b.score - a.score);
```

Eight sentences about air pollution, and the query *car*. None of them contains the word "car". A `LIKE '%car%'` finds nothing. The model finds this:

| Score | Sentence |
| --- | --- |
| 0.36 | Diesel vehicle traffic is the main source of nitrogen dioxide. |
| 0.25 | Low-emission zones ban older vehicles from entering. |
| 0.12 | Trees in the city absorb part of the smog. |

It knows that a car is a vehicle. Nobody wrote that rule: it comes from training. The model is about 118 MB and it was trained on many languages. You can try it, with a distance matrix and a famous text to search, in the [Embedding Lab](/lab/browser-llm-bench/embeddings.html).

It's the idea behind RAG: before asking an LLM, you search your documents by meaning and give it the closest passages.

## What to take away

- A small LLM runs in a web page with a dozen lines of JavaScript, no server and no API key.
- Two choices decide almost everything: how heavy the weights are (`dtype`) and where the math runs (`device`).
- Not every transformer writes: an embedding model turns sentences into vectors, and that's enough to search by meaning.
- Small models are fast to download and wrong often. They are great for learning how an LLM works, not for answers you need to trust.

## Go deeper

- [Transformers.js documentation](https://huggingface.co/docs/transformers.js)
- [onnx-community on Hugging Face](https://huggingface.co/onnx-community): models ready for the browser
- [WebLLM](https://webllm.mlc.ai): another engine for LLMs in the browser, built on WebGPU
- [Built-in AI in Chrome](https://developer.chrome.com/docs/ai/built-in): a model that ships with the browser itself
- [How many r's in strawberry?](https://janmaru.github.io/articles/how-many-rs-in-strawberry/): why the model gets it wrong
