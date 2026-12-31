# acronous (JavaScript)

Zero-dependency client for the [Acronous LLM](https://github.com/hriteshkumarpatro-design/Acronous-LLM) self-hosted runtime.

```bash
npm i acronous
```

```js
import { chat, activeModels } from "acronous";

const answer = await chat("In two sentences, explain why the sky looks blue.", {
  apiKey: "ak_...", // create at https://acronous.com
});
console.log(answer.response);

// Private VPS brain only (X-Acronous-Internal-Key required):
const models = await activeModels({
  baseUrl: "http://127.0.0.1:8000",
  internalKey: process.env.ACRONOUS_INTERNAL_SECRET,
});
console.log(models.models);
```

Ollama one-liner: `ollama run hriteshkumarpatro/acronous`

Python package: `pip install acronous` · Hugging Face: [Acronous org](https://huggingface.co/Acronous)

Apache-2.0 · Built in India by Hritesh Kumar Patro / Acronous.
