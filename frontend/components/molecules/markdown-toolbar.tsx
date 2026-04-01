import { useEffect, useState } from "react";
import MarkdownPreview from '@uiw/react-markdown-preview';

// ==========================================
// 1. The New Toolbar Component
// ==========================================
export default function MarkdownToolbar({ activeMode, onModeChange }: { activeMode: 'preview' | 'edit', onModeChange: (mode: 'preview' | 'edit') => void}) {
  return (
    <div style={{ 
      display: 'flex', 
      alignItems: 'center', 
      gap: '12px', 
      padding: '12px 16px', 
      borderBottom: '1px solid #e1e4e8', 
      backgroundColor: '#ffffff' 
    }}>
      
      {/* The Pill Toggle Container */}
      <div style={{ 
        display: 'flex', 
        backgroundColor: '#f3f1eb', // Matches the beige background from your image
        borderRadius: '20px', 
        padding: '4px',
        gap: '4px'
      }}>
        
        {/* Preview Button (Eye Icon) */}
        <button 
          onClick={() => onModeChange('preview')}
          style={{
            display: 'flex', justifyContent: 'center', alignItems: 'center',
            width: '36px', height: '32px',
            border: 'none',
            borderRadius: '16px', // Gives it the rounded, pill shape
            backgroundColor: activeMode === 'preview' ? '#ffffff' : 'transparent',
            boxShadow: activeMode === 'preview' ? '0 1px 3px rgba(0,0,0,0.1)' : 'none',
            cursor: 'pointer',
            color: '#1f2328'
          }}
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
          style={{
            display: 'flex', justifyContent: 'center', alignItems: 'center',
            width: '36px', height: '32px',
            border: 'none',
            borderRadius: '16px',
            backgroundColor: activeMode === 'edit' ? '#ffffff' : 'transparent',
            boxShadow: activeMode === 'edit' ? '0 1px 3px rgba(0,0,0,0.1)' : 'none',
            cursor: 'pointer',
            color: '#555'
          }}
          title="Edit"
        >
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
            <polyline points="16 18 22 12 16 6" />
            <polyline points="8 6 2 12 8 18" />
          </svg>
        </button>
      </div>
      
    </div>
  );
}