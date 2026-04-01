const fetcher = async (targetUrl: string) => {
  try {
    console.log("ine here! ")
    const response = await fetch('http://127.0.0.1:8000/urls', {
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

    // Assuming your Python backend returns JSON data
    const data = await response.json();
    console.log("this is the data!", data);
    return data;

  } catch (error) {
    console.error('Error sending URL to the server:', error);
    // Re-throw if you want the calling component to handle the error state
    throw error; 
  }
};

export default fetcher;