'use client'; 
import fetcher from "@/utils/fetcher";
import { useState } from "react"
import MarkDownViewer from "@/components/molecules/markdown-viewer";
import Toggle from "@/components/molecules/toggle-ai";
import UrlInput from "../molecules/url-input";
import SubmitButton from "../molecules/submit-button";
import ToastAlert from "../atoms/toast-alert";

export default function LlmMainBody(){
  const [url, setUrl] = useState("")
  const [isFullText, setIsFullText] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [llmtxt, setLlmtxt] = useState("");
  const [error, setError] = useState<string | null>(null);

  const onClick = async (url: string) => {
    setIsLoading(true);
    setLlmtxt("");
    setError(null);
    
    try {
      let formattedUrl = url.trim();
      if (!/^https?:\/\//i.test(formattedUrl)) {
        formattedUrl = `https://${formattedUrl}`;
      }
      await fetcher(formattedUrl, (newChunk) => {
      await fetcher(formattedUrl, isFullText, (newChunk) => {
        // Use the functional state update to safely append the new text
        setLlmtxt((prevText) => prevText + newChunk);
        setIsLoading(false); 
      });
    } catch (err) {
      const message = err instanceof Error ? err.message : "Something went wrong";
      if (message.includes("429")) {
        setError("Rate limit exceeded. Please wait a moment and try again.");
      } else {
        setError(message);
      }
      setIsLoading(false);
    }
  };
  return (
    <div className="flex flex-col w-full max-w-2xl gap-4 mx-auto">
      <div className="flex flex-col justify-between border border-gray-300 rounded-xl p-4 w-full max-w-2xl shadow-sm">
        <UrlInput url={url} isLoading ={isLoading} onUrlChange={setUrl} onSubmit={onClick} ></UrlInput>
        <section className="flex items-center justify-end gap-4 mt-4">
          <Toggle checked={isFullText} onChange={setIsFullText} label="ai asissted"/>

          <SubmitButton isLoading={isLoading} disabled={url.trim() === ""} onClick={() => onClick(url)} />
        </section>
      </div>
      <section>
        <MarkDownViewer llmtxt={llmtxt}></MarkDownViewer>
      </section>
      {error && <ToastAlert message={error} onClose={() => setError(null)} />}
    </div>
  )


}



