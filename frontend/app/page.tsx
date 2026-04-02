import { Main } from "next/document";
import MainApp from "@/components/organisms/mainapp";
import Description from "@/components/atoms/description";
import UrlInput from "@/components/molecules/url-input";
import Heading from "@/components/atoms/heading";
import LlmMainBody from "@/components/organisms/llmtxt-body";
export default function Home() {
  return (

  <div className="flex flex-col mt-20 place-items-center min-h-screen p-4 overflow-y-auto">
    <Heading text={"easy llmtxt"} highlight={"."}></Heading>
    <Description text={"generate llm.txt files for any website"}></Description>
    <LlmMainBody></LlmMainBody>
  </div>

  );
}
