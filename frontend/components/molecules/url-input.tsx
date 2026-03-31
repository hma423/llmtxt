'use client';

import { useState } from "react"

export default function UrlInput(){
  const [content, setContent] = useState("")

  return(
    <div className="flex flex-col justify-between border rounded-xl p-4 w-full max-w-2xl" >
      <input
        placeholder="www.example.com"
        className="p-2 rounded outline-none text-black"
        value={content}
        onChange={(e) => setContent(e.target.value)}
        required>
      </input>

      <button className="bg-red-300 rounded w-min px-2 py-1"
        onClick={() => console.log(content)}> 
        submit 
      </button>
    </div>
    
  )
}