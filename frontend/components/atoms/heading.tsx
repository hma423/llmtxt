export default function Heading({
  text,
  highlight,
}: {
  text: React.ReactNode;
  highlight?: string;
}) {
  return (
    <h1 className="font-size: clamp(2.2rem, 5.5vw, 3.5rem); font-weight: 800; line-height: 1.07; letter-spacing: -.025em; color: #f0f6fc; margin-bottom: 14px">
      {text}
      {highlight && (
        <em className="not-italic text-[#f4a261]"> {highlight}</em>
      )}
    </h1>
  );
}