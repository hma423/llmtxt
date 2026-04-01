'use client';

import fetcher from "@/utils/fetcher";
import { useEffect, useState } from "react"
import MarkDownViewer from "@/components/molecules/markdown-viewer";
export default function UrlInput(){
  const [url, setUrl] = useState("")
  const [llmtxt, setLlmtxt] = useState("")
  const [isLoading, setIsLoading] = useState(false);
  
  const onClick = async (url: string) => {
    setIsLoading(true);
    setLlmtxt(""); // Clear the previous screen
    
    try {
      let formattedUrl = url.trim();
      if (!/^https?:\/\//i.test(formattedUrl)) {
        formattedUrl = `https://${formattedUrl}`;
      }
      // Pass the URL and a callback function that updates your state
      await fetcher(formattedUrl, (newChunk) => {
        // Use the functional state update to safely append the new text
        setLlmtxt((prevText) => prevText + newChunk);
        // Optional: Turn off the loading spinner the moment the first chunk arrives
        setIsLoading(false); 
      });
    } catch (error) {
      console.error("Failed to stream data", error);
      setIsLoading(false);
    }
  };

  return(
    <div className="flex flex-col w-full max-w-2xl gap-4 mx-auto">
      <div className="flex flex-col justify-between border border-gray-300 rounded-xl p-4 w-full max-w-2xl shadow-sm" >
        <input
          placeholder="www.example.com"
          className="p-2 rounded outline-none text-black "
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Enter' && url.trim() !== "" && !isLoading) {
              onClick(url);
            }
          }}
          required>
        </input>
        <section className="flex justify-end">
          <button className={`rounded w-min px-2 py-1 text-white mt-2 ${
              url.trim() === "" ? 'bg-[#ffd6d6]' : 'bg-[#fd8a8a]'
            }`}
            onClick={()=>onClick(url)}
            disabled={url.trim() === ""}> 
            submit
          </button>
        </section>

      </div>
      <section>
        <MarkDownViewer llmtxt={llmtxt}></MarkDownViewer>
      </section>
    </div>

  )
}