export default function Heading({text, highlight, }: {text: React.ReactNode; highlight?: string;}) {
  return (
    <h1 className="mt-3 font-sans text-8xl font-bold ">
      {text}{highlight && (<span className="text-[#fd8a8a] not-italic -ml-7"> {highlight}</span>)}</h1>
  );
}