// Runs one model in its own thread, so the page never freezes while the model computes.
// The page starts a new worker for every model and terminates it at the end: that frees the memory.
// In:  { repo, dtype, device, think, maxNew, thinkMax, questions: [text, …] }
// Out: { type: 'status', text } · { type: 'loaded', load } · { type: 'answer', i, raw, tokens, thinkTokens, ttft, tps } · { type: 'done' } · { type: 'error', message }
const LIB = 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1';

self.onmessage = async ({ data: job }) => {
  try {
    const lib = await import(LIB);
    const t0 = performance.now();
    const tokenizer = await lib.AutoTokenizer.from_pretrained(job.repo);
    const model = await lib.AutoModelForCausalLM.from_pretrained(job.repo, {
      dtype: job.dtype, device: job.device,
      progress_callback: (e) => {
        if (e.status === 'progress' && e.total > 1e6) self.postMessage({ type: 'status', text: `downloading ${e.file} ${Math.round(e.loaded / 1e6)} / ${Math.round(e.total / 1e6)} MB` });
      },
    });
    self.postMessage({ type: 'loaded', load: (performance.now() - t0) / 1000 });

    for (const [i, text] of job.questions.entries()) {
      self.postMessage({ type: 'status', text: `question ${i + 1} of ${job.questions.length}` });
      const opts = { tokenize: false, add_generation_prompt: true };
      if (job.think !== undefined) opts.enable_thinking = job.think;
      const enc = tokenizer(tokenizer.apply_chat_template([{ role: 'user', content: text }], opts));
      let first = null, n = 0;
      const streamer = new lib.TextStreamer(tokenizer, {
        skip_prompt: true, callback_function: () => {},
        token_callback_function: () => { n++; if (first === null) first = performance.now(); if (n % 8 === 0) self.postMessage({ type: 'status', text: `question ${i + 1} of ${job.questions.length}, ${n} tokens` }); },
      });
      const start = performance.now();
      const out = await model.generate({ ...enc, max_new_tokens: job.maxNew + (job.think ? job.thinkMax : 0), do_sample: false, streamer });
      const end = performance.now();
      const gen = out.slice(null, [enc.input_ids.dims.at(-1), null]);
      const tokens = gen.dims.at(-1) || n;
      // Tokens spent thinking: up to and including </think> (0 when the model does not reason)
      const ids = gen.tolist()[0].map(Number);
      const closeId = job.think ? tokenizer.encode('</think>', { add_special_tokens: false })[0] : null;
      const close = closeId === null ? -1 : ids.indexOf(closeId);
      const thinkTokens = !job.think ? 0 : close >= 0 ? close + 1 : tokens;
      self.postMessage({
        type: 'answer', i, tokens, thinkTokens,
        raw: tokenizer.batch_decode(gen, { skip_special_tokens: true })[0],
        ttft: first ? (first - start) / 1000 : null,
        tps: first && tokens > 1 ? (tokens - 1) / ((end - first) / 1000) : null,
      });
    }
    await model.dispose?.();
    self.postMessage({ type: 'done' });
  } catch (e) {
    self.postMessage({ type: 'error', message: String(e?.message || e) });
  }
};
