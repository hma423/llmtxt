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
      
      <div className="relative flex items-center">
        <div
          className={`w-12 h-7 rounded-full transition-colors duration-300 ease-in-out ${
            checked ? 'bg-[#fd8a8a]' : 'bg-gray-100/80 shadow-inner'
          }`}
        />
        <div
          className={`absolute left-0.5 w-6 h-6 bg-white rounded-full shadow-md transition-transform duration-300 ease-in-out ${
            checked ? 'translate-x-5' : 'translate-x-0'
          }`}
        />
      </div>

      {label && (
        <span className="text-black font-medium text-xl">
          {label}
        </span>
      )}
    </label>
  );
}