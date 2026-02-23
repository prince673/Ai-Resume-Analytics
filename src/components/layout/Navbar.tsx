"use client"

import Link from "next/link"
import { buttonVariants } from "@/components/ui/button"
import { FileText, Github } from "lucide-react"

export function Navbar() {
    return (
        <nav className="sticky top-0 z-50 w-full border-b border-slate-200 bg-white/80 backdrop-blur-md">
            <div className="container mx-auto flex h-16 items-center justify-between px-4 md:px-6">
                <Link href="/" className="flex items-center gap-2">
                    <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-primary text-white">
                        <FileText className="h-5 w-5" />
                    </div>
                    <span className="text-xl font-bold tracking-tight text-slate-900">
                        ResumeAI
                    </span>
                </Link>
                <div className="hidden md:flex items-center gap-6 text-sm font-medium text-slate-600">
                    <Link href="#features" className="hover:text-primary transition-colors">
                        Features
                    </Link>
                    <Link href="#how-it-works" className="hover:text-primary transition-colors">
                        How it Works
                    </Link>
                    <Link href="#" className="hover:text-primary transition-colors">
                        Pricing
                    </Link>
                </div>
                <div className="flex items-center gap-4">
                    <Link
                        href="https://github.com"
                        target="_blank"
                        rel="noreferrer"
                        className={buttonVariants({ variant: "ghost", size: "icon" })}
                    >
                        <Github className="h-5 w-5" />
                        <span className="sr-only">GitHub</span>
                    </Link>
                    <Link href="/upload" className={buttonVariants()}>
                        Analyze Resume
                    </Link>
                </div>
            </div>
        </nav>
    )
}
