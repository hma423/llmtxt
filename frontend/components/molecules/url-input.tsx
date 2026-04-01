'use client';

import fetcher from "@/utils/fetcher";
import { useEffect, useState } from "react"
import MarkDownViewer from "@/components/molecules/markdown-viewer";
export default function UrlInput(){
  const [url, setUrl] = useState("")
  const [llmtxt, setLlmtxt] = useState("")

  const onClick =  async (url: string)=>{
    const data = await fetcher(url)
    setLlmtxt(data["llm.txt"])
    console.log(data)
  }
  useEffect(()=>{



  })
  return(
    <div className="flex flex-col w-full max-w-2xl gap-4 mx-auto">
      <div className="flex flex-col justify-between border border-gray-300 rounded-xl p-4 w-full max-w-2xl shadow-sm" >
        <input
          placeholder="www.example.com"
          className="p-2 rounded outline-none text-black "
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          required>
        </input>
        <section className="flex justify-end">
          <button className={`rounded w-min px-2 py-1 text-white mt-2 ${
              url.trim() === "" ? 'bg-orange-300' : 'bg-amber-600'
            }`}
            onClick={()=>onClick(url)}
            disabled={url.trim() === ""}> 
            submit
          </button>
        </section>

        {/* need to do ui streaming for this */}

      </div>
      <section>
        <MarkDownViewer llmtxt={llmtxt}></MarkDownViewer>
      </section>
    </div>

  )
}