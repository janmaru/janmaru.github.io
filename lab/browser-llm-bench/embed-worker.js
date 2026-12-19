// Runs the embedding model in its own thread, so the page never freezes while it loads or computes.
// In:  { type: 'load', repo, dtype } · { type: 'embed', id, texts: [...] }
// Out: { type: 'status', text } · { type: 'loaded', load } · { type: 'vectors', id, vectors, ms } · { type: 'error', message }
const LIB = 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1';
let embed = null;

self.onmessage = async ({ data: job }) => {
  try {
    if (job.type === 'load') {
      const { pipeline } = await import(LIB);
      const t0 = performance.now();
      embed = await pipeline('feature-extraction', job.repo, {
        dtype: job.dtype, device: 'wasm',
        progress_callback: (e) => {
          if (e.status === 'progress' && e.total > 1e6) self.postMessage({ type: 'status', text: `downloading ${e.file} ${Math.round(e.loaded / 1e6)} / ${Math.round(e.total / 1e6)} MB` });
        },
      });
      self.postMessage({ type: 'loaded', load: (performance.now() - t0) / 1000 });
    } else if (job.type === 'embed') {
      const t0 = performance.now();
      const vectors = (await embed(job.texts, { pooling: 'mean', normalize: true })).tolist();  // one normalized vector per text
      self.postMessage({ type: 'vectors', id: job.id, vectors, ms: performance.now() - t0 });
    }
  } catch (e) {
    self.postMessage({ type: 'error', message: String(e?.message || e) });
  }
};
