'use client'; 
import fetcher from "@/utils/fetcher";
import { useEffect, useState } from "react"
import MarkDownViewer from "@/components/molecules/markdown-viewer";
import Toggle from "@/components/molecules/toggle-ai";
import UrlInput from "../molecules/url-input";

export default function LlmMainBody(){
  const [url, setUrl] = useState("")
  const [isFullText, setIsFullText] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [llmtxt, setLlmtxt] = useState("");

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
  return (
    <div className="flex flex-col w-full max-w-2xl gap-4 mx-auto">
      <div className="flex flex-col justify-between border border-gray-300 rounded-xl p-4 w-full max-w-2xl shadow-sm">
        <UrlInput url={url} isLoading ={isLoading} onUrlChange={setUrl} onSubmit={onClick} ></UrlInput>
        <section className="flex items-center justify-end gap-6 mt-4">
          <Toggle checked={isFullText} 
            onChange={setIsFullText}>
          </Toggle>
          <button className={`rounded w-min px-2 py-1 text-white ${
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



