export default function Description({
  text,
}: {
  text: React.ReactNode;
}) {
  return (
    <p className="font-sans text-2xl m-4">
      {text}
    </p>
  );
}