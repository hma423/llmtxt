'use client';

// Look how clean this is now! No fetcher, no state.
interface UrlInputProps {
  url: string;
  isLoading: boolean;
  onUrlChange: (newUrl: string) => void;
  onSubmit: (url: string) => void;
}

export default function UrlInput({ url, isLoading, onUrlChange, onSubmit }: UrlInputProps) {

  return (
    <input
      placeholder="www.example.com"
      className="p-2 rounded outline-none text-black disabled:opacity-50"
      value={url}
      onChange={(e) => onUrlChange(e.target.value)}
      onKeyDown={(e) => {
        if (e.key === 'Enter' && url.trim() !== "" && !isLoading) {
          onSubmit(url);
        }
      }}
      disabled={isLoading}
      required
    />
  );
}