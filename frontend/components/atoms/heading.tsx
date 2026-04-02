export default function Heading({text, highlight, }: {text: React.ReactNode; highlight?: string;}) {
  return (
    <h1 className="mt-3 font-sans text-5xl sm:text-7xl md:text-8xl font-bold">
      {text}{highlight && (<span className="text-[#fd8a8a] not-italic sm:-ml-5 md:-ml-7 -ml-4"> {highlight}</span>)}</h1>
  );
}