export default function Description({
  text,
}: {
  text: React.ReactNode;
}) {
  return (
    <p className="text-base text-[#5a7a8a] leading-[1.65] max-w-[520px] mb-10">
      {text}
    </p>
  );
}