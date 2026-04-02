import { useEffect, useState} from "react";
import MarkdownPreview from '@uiw/react-markdown-preview';
import MarkdownToolbar from "@/components/molecules/markdown-toolbar";
export default function MarkDownViewer({llmtxt}:  {llmtxt: string}){


  const [llmContent, setLlmContent] = useState("")
  const [viewMode, setViewMode] = useState<'preview' | 'edit'>('preview');
  useEffect (()=>{
    setLlmContent(llmtxt);
  } ,[llmtxt]);
  if (!llmContent) return null;

  return (
    <div className="border border-gray-300 rounded-xl overflow-hidden">
        <MarkdownToolbar activeMode={viewMode} onModeChange={(mode)=> setViewMode(mode)} content = {llmContent}></MarkdownToolbar>
        {viewMode == "preview" ?(
        <MarkdownPreview 
          source={llmContent} 
          style={{ 
            padding: 16,
            maxHeight: '500px', 
            overflowY: 'auto'   
          }} 
        />) :
        <textarea 
          value={llmContent}
          onChange={(e) => setLlmContent(e.target.value)}
          className="w-full h-[500px] p-4 m-0 bg-[#1e1e1e] text-[#d4d4d4] font-mono text-sm border-none outline-none focus:outline-none focus:ring-0 resize-none box-border"
        ></textarea>
        }
    </div>
  );


}