'use client';

import { useState } from "react"

export default function UrlInput(){
  const [content, setContent] = useState("")

  return(
    <div className="flex flex-col justify-between border border-gray-300 rounded-xl p-4 w-full max-w-2xl shadow-sm" >
      <input
        placeholder="www.example.com"
        className="p-2 rounded outline-none text-black "
        value={content}
        onChange={(e) => setContent(e.target.value)}
        required>
      </input>
      <section className="flex justify-end">
        <button className={`rounded w-min px-2 py-1 text-white mt-2 ${
            content.trim() === "" ? 'bg-orange-300' : 'bg-amber-600'
          }`}
          onClick={() => console.log(content)}
          disabled={content.trim() === ""}> 
          submit
        </button>
      </section>
    </div>
  )
}