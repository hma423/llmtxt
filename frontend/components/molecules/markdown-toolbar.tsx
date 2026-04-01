import { useEffect, useState } from "react";
import MarkdownPreview from '@uiw/react-markdown-preview';

// ==========================================
// 1. The New Toolbar Component
// ==========================================
export default function MarkdownToolbar({ activeMode, onModeChange, content}: { activeMode: 'preview' | 'edit', onModeChange: (mode: 'preview' | 'edit') => void, content: string}) {
  const [copied, setCopied] = useState(false);

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(content);
      setCopied(true);
      setTimeout(() => {
        setCopied(false);
      }, 2000);
    } catch (err) {
      console.error('Failed to copy text: ', err);
    }
  };
  const handleDownload = () => {
    const blob = new Blob([content], { type: 'text' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'llm.txt';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  };
  return (
    <div className="flex items-center gap-3 py-3 px-4 border-b border-[#e1e4e8] bg-white">
      
      {/* The Pill Toggle Container */}
      <div className="flex gap-1 p-1 bg-[#f3f1eb] rounded-full">
        
        {/* Preview Button (Eye Icon) */}
        <button 
          onClick={() => onModeChange('preview')}
          className={`flex justify-center items-center w-9 h-8 rounded-full cursor-pointer text-[#1f2328] transition-all duration-200 ${
              activeMode === 'preview' ? 'bg-white shadow-sm' : 'bg-transparent shadow-none'
            }`}
          title="Preview"
        >
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
            <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z" />
            <circle cx="12" cy="12" r="3" />
          </svg>
        </button>

        {/* Edit Button (</> Icon) */}
        <button 
          onClick={() => onModeChange('edit')}
          className={`flex justify-center items-center w-9 h-8 rounded-full cursor-pointer text-[#555] transition-all duration-200 ${
              activeMode === 'edit' ? 'bg-white shadow-sm' : 'bg-transparent shadow-none'
          }`}
          title="Edit"
        >
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
            <polyline points="16 18 22 12 16 6" />
            <polyline points="8 6 2 12 8 18" />
          </svg>
        </button>
      </div>
      <div className="flex gap-2">
        <button 
          onClick={handleCopy}
          className={`flex items-center gap-1.5 h-8 px-3 rounded-full cursor-pointer text-[13px] font-medium transition-all duration-200 bg-white hover:bg-[#f3f1eb]`}          
          title="Copy Markdown"
        >
          {copied ?

            (<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <polyline points="20 6 9 17 4 12" />
            </svg>)
  
            :
            
            (<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <rect x="9" y="9" width="13" height="13" rx="2" ry="2" />
              <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1" />
              </svg>)
          }
        </button>

        <button 
          className="flex items-center gap-1.5 h-8 px-3 bg-transparent rounded-full cursor-pointer text-[#555] text-[13px] bg-[#f3f1eb] font-medium bg-white hover:bg-[#f3f1eb] transition-all duration-200"
          title="Download File"
          onClick={()=> handleDownload()}
        >
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
            <polyline points="7 10 12 15 17 10" />
            <line x1="12" y1="15" x2="12" y2="3" />
          </svg>
        </button>
      </div>
    </div>
  );
}