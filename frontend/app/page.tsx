import { Main } from "next/document";
import MainApp from "@/components/organisms/mainapp";
import SearchBar from "@/components/molecules/search-bar";
import Description from "@/components/atoms/description";
import { HeroText } from "@/components/molecules/main-title";
import UrlInput from "@/components/molecules/url-input";
export default function Home() {
  return (

  <div className="min-h-screen grid place-items-center">
    <UrlInput />
  </div>

  );
}
