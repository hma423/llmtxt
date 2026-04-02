import React from 'react';

interface ToggleProps {
  checked: boolean;
  onChange: (checked: boolean) => void;
  label?: string;
}

export default function Toggle({ checked, onChange, label }: ToggleProps) {
  return (
    <label className="flex items-center cursor-pointer gap-3">
      {/* Hidden Checkbox */}
      <input
        type="checkbox"
        className="sr-only"
        checked={checked}
        onChange={(e) => onChange(e.target.checked)}
        role="switch"
        aria-checked={checked}
      />
      
      {/* Toggle Track & Knob Container */}
      <div className="relative flex items-center">
        {/* Track */}
        <div
          className={`w-12 h-7 rounded-full transition-colors duration-300 ease-in-out ${
            checked ? 'bg-blue-500' : 'bg-gray-100/80 shadow-inner'
          }`}
        />
        
        {/* Knob */}
        <div
          className={`absolute left-0.5 w-6 h-6 bg-white rounded-full shadow-md transition-transform duration-300 ease-in-out ${
            checked ? 'translate-x-5' : 'translate-x-0'
          }`}
        />
      </div>

      {/* Label (Optional) */}
      {label && (
        <span className="text-[#8c4a1e] font-medium text-lg">
          {label}
        </span>
      )}
    </label>
  );
}