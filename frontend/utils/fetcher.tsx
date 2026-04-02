import urlJoin from 'url-join';

const endpoint = process.env.NEXT_PUBLIC_BACKEND_ENDPOINT!;
const fetcher = async (targetUrl: string, onChunk: (text: string) => void) => {
  try {
    console.log("starting streaming")
    const response = await fetch(urlJoin(endpoint, "/urls"), {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      // Stringify the object containing the URL so the server can parse it
      body: JSON.stringify({ url: targetUrl }),
    });

    // Catch non-200 HTTP responses
    if (!response.ok) {
          throw new Error(`HTTP error! Status: ${response.status}`);
    }

    if (!response.body) {
      throw new Error("ReadableStream is not supported by this browser.");
    }

    // Assuming your Python backend returns JSON data
    const reader = response.body.getReader();
    // 2. Create a decoder to translate raw bytes into text
    const decoder = new TextDecoder('utf-8');
    
    let done = false;

    // 3. Loop and read chunks as long as the stream is open
    while (!done) {
      const { value, done: readerDone } = await reader.read();
      done = readerDone;

      if (value) {
        // Decode the chunk and tell it to keep the stream context open
        const chunk = decoder.decode(value, { stream: true });
        
        // 4. Pass the new text chunk back to the React component
        onChunk(chunk);
      }
    }
  } catch (error) {
    console.error('Error sending URL to the server:', error);
    throw error; 
  }
};

export default fetcher;