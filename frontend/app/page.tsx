import { Main } from "next/document";
import Description from "@/components/atoms/description";
import Heading from "@/components/atoms/heading";
import LlmMainBody from "@/components/organisms/llmtxt-body";
import CompactText from "@/components/atoms/compact-text";
export default function Home() {
  return (

  <div className="flex flex-col mt-20 place-items-center min-h-screen p-4 overflow-y-auto">
    <Heading text={"easy llmtxt"} highlight={"."}></Heading>
    <Description text={"generate llm.txt files for any website"}></Description>
    <section className = "-mt-6">
      <CompactText text={"paste your website url below"}></CompactText>
    </section>
    <LlmMainBody></LlmMainBody>
  </div>

  );
}
