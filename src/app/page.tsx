import { Navbar } from "@/components/layout/Navbar"
import { Footer } from "@/components/layout/Footer"
import { HeroSection } from "@/components/features/landing/HeroSection"
import { FeaturesSection } from "@/components/features/landing/FeaturesSection"
import { HowItWorksSection } from "@/components/features/landing/HowItWorksSection"

export default function Home() {
  return (
    <div className="flex min-h-screen flex-col">
      <Navbar />
      <main className="flex-1">
        <HeroSection />
        <FeaturesSection />
        <HowItWorksSection />
      </main>
      <Footer />
    </div>
  )
}
