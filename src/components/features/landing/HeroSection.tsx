"use client"

import Link from "next/link"
import { buttonVariants } from "@/components/ui/button"
import { cn } from "@/lib/utils"
import { ArrowRight, UploadCloud } from "lucide-react"

export function HeroSection() {
    return (
        <section className="relative overflow-hidden bg-slate-50 pt-16 pb-32 md:pt-32">
            <div className="absolute inset-0 bg-[url('/grid-pattern.svg')] bg-center [mask-image:linear-gradient(180deg,white,rgba(255,255,255,0))]" />

            <div className="container relative mx-auto px-4 md:px-6 text-center">
                <div className="inline-flex items-center rounded-full border border-blue-200 bg-blue-50 px-3 py-1 text-sm font-medium text-blue-600 mb-8">
                    <span className="flex h-2 w-2 rounded-full bg-blue-600 mr-2 animate-pulse"></span>
                    Now with AI-Powered ATS Scoring
                </div>

                <h1 className="text-4xl font-extrabold tracking-tight text-slate-900 sm:text-5xl md:text-6xl lg:text-7xl mb-6">
                    Optimize Your Resume with <span className="text-primary bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-indigo-600">AI Precision</span>
                </h1>

                <p className="mx-auto max-w-2xl text-lg text-slate-600 mb-10 md:text-xl">
                    Parse, Analyze, Detect Flaws, Extract Skills & Get Professional Feedback in seconds.
                    Beat the ATS and land your dream job.
                </p>

                <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
                    <Link
                        href="/upload"
                        className={cn(buttonVariants({ size: "lg" }), "h-14 px-8 text-lg w-full sm:w-auto hover:scale-105 transition-transform")}
                    >
                        <UploadCloud className="mr-2 h-5 w-5" />
                        Upload Resume
                    </Link>
                    <Link
                        href="#demo"
                        className={cn(buttonVariants({ variant: "outline", size: "lg" }), "h-14 px-8 text-lg w-full sm:w-auto hover:bg-slate-50")}
                    >
                        Try Demo <ArrowRight className="ml-2 h-5 w-5" />
                    </Link>
                </div>

                {/* Mock Stats or Trust Badges could go here */}
                <div className="mt-12 text-sm text-slate-500">
                    Trusted by job seekers from Google, Amazon, and Microsoft
                </div>
            </div>
        </section>
    )
}
