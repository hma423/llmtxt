export default function CompactText({text}: {text: React.ReactNode}) {
  return (
    <p className="font-sans text-lg m-4">
      {text}
    </p>
  );
}