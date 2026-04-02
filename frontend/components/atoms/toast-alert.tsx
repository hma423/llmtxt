'use client';
import { useEffect } from "react";

interface ToastAlertProps {
  message: string;
  onClose: () => void;
  duration?: number;
}

export default function ToastAlert({ message, onClose, duration = 5000 }: ToastAlertProps) {
  useEffect(() => {
    const timer = setTimeout(onClose, duration);
    return () => clearTimeout(timer);
  }, [onClose, duration]);

  return (
    <div className="fixed bottom-6 right-6 z-50 flex items-center gap-3 bg-[#fd8a8a] text-white px-5 py-3 rounded-xl shadow-lg animate-slide-in">
      <span className="text-sm font-medium">{message}</span>
      <button onClick={onClose} className="text-white/80 hover:text-white text-lg leading-none">
        &times;
      </button>
    </div>
  );
}
