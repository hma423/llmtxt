import { useEffect, useState} from "react";
import MarkdownPreview from '@uiw/react-markdown-preview';
export default function MarkDownViewer({llmtxt}:  {llmtxt: string}){
  const [llmContent, setLlmContent] = useState("")
  useEffect (()=>{
    setLlmContent(llmtxt);
  } ,[llmtxt]);


  return (
    <MarkdownPreview source={llmContent} style={{ padding: 16 }} />
  )


}