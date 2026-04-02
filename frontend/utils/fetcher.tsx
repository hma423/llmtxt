import urlJoin from 'url-join';

const TIMEOUT_MS = 120_000;

const endpoint = process.env.NEXT_PUBLIC_BACKEND_ENDPOINT;
if (!endpoint) {
  console.error("NEXT_PUBLIC_BACKEND_ENDPOINT is not set");
}

const fetcher = async (targetUrl: string, aiAssisted: boolean, onChunk: (text: string) => void) => {
  if (!endpoint) {
    throw new Error("Backend endpoint is not configured.");
  }

  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), TIMEOUT_MS);

  try {
    const response = await fetch(urlJoin(endpoint, "/urls"), {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ url: targetUrl, ai_assisted: aiAssisted }),
      signal: controller.signal,
    });

    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    if (!response.body) {
      throw new Error("ReadableStream is not supported by this browser.");
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder('utf-8');

    let done = false;
    while (!done) {
      const { value, done: readerDone } = await reader.read();
      done = readerDone;

      if (value) {
        const chunk = decoder.decode(value, { stream: true });
        onChunk(chunk);
      }
    }
  } catch (error) {
    if (error instanceof DOMException && error.name === 'AbortError') {
      throw new Error("Request timed out. The server took too long to respond.");
    }
    throw error;
  } finally {
    clearTimeout(timeout);
  }
};

export default fetcher;