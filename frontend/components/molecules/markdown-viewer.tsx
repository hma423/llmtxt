import { useEffect, useState} from "react";
import MarkdownPreview from '@uiw/react-markdown-preview';
import MarkdownToolbar from "@/components/molecules/markdown-toolbar";
export default function MarkDownViewer({llmtxt}:  {llmtxt: string}){
  const [llmContent, setLlmContent] = useState("")
  const [viewMode, setViewMode] = useState<'preview' | 'edit'>('preview');
  useEffect (()=>{
    setLlmContent(llmtxt);
  } ,[llmtxt]);


  return (
    
    <div>

        <MarkdownToolbar activeMode={viewMode} onModeChange={(mode)=> setViewMode(mode)}></MarkdownToolbar>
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
            style={{ 
              width: '100%',
              height: '500px', 
              boxSizing: 'border-box',
              margin: 0, 
              padding: 16, 
              backgroundColor: '#1e1e1e', 
              color: '#d4d4d4', 
              fontFamily: 'monospace',
              fontSize: '14px',
              border: 'none',
              outline: 'none',
              resize: 'none',
            }}
        ></textarea>
        }

    </div>
  );


}