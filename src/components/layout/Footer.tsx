import Link from "next/link"
import { FileText, Twitter, Linkedin, Facebook } from "lucide-react"

export function Footer() {
    return (
        <footer className="border-t border-slate-200 bg-white">
            <div className="container mx-auto px-4 py-12 md:px-6">
                <div className="grid grid-cols-1 gap-8 md:grid-cols-4">
                    <div className="space-y-4">
                        <Link href="/" className="flex items-center gap-2">
                            <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-primary text-white">
                                <FileText className="h-5 w-5" />
                            </div>
                            <span className="text-xl font-bold tracking-tight text-slate-900">
                                ResumeAI
                            </span>
                        </Link>
                        <p className="text-sm text-slate-500">
                            AI-powered resume analytics to help you land your dream job. Get instant feedback and actionable insights.
                        </p>
                    </div>
                    <div>
                        <h3 className="mb-4 text-sm font-semibold text-slate-900">Product</h3>
                        <ul className="space-y-2 text-sm text-slate-600">
                            <li><Link href="#" className="hover:text-primary">Features</Link></li>
                            <li><Link href="#" className="hover:text-primary">Pricing</Link></li>
                            <li><Link href="#" className="hover:text-primary">API</Link></li>
                        </ul>
                    </div>
                    <div>
                        <h3 className="mb-4 text-sm font-semibold text-slate-900">Resources</h3>
                        <ul className="space-y-2 text-sm text-slate-600">
                            <li><Link href="#" className="hover:text-primary">Blog</Link></li>
                            <li><Link href="#" className="hover:text-primary">Resume Templates</Link></li>
                            <li><Link href="#" className="hover:text-primary">Career Tips</Link></li>
                        </ul>
                    </div>
                    <div>
                        <h3 className="mb-4 text-sm font-semibold text-slate-900">Legal</h3>
                        <ul className="space-y-2 text-sm text-slate-600">
                            <li><Link href="#" className="hover:text-primary">Privacy Policy</Link></li>
                            <li><Link href="#" className="hover:text-primary">Terms of Service</Link></li>
                            <li><Link href="#" className="hover:text-primary">Cookie Policy</Link></li>
                        </ul>
                    </div>
                </div>
                <div className="mt-12 flex flex-col items-center justify-between gap-4 border-t border-slate-200 pt-8 md:flex-row">
                    <p className="text-xs text-slate-500">
                        © {new Date().getFullYear()} ResumeAI Inc. All rights reserved.
                    </p>
                    <div className="flex gap-4">
                        <Link href="#" className="text-slate-400 hover:text-slate-600">
                            <Twitter className="h-5 w-5" />
                            <span className="sr-only">Twitter</span>
                        </Link>
                        <Link href="#" className="text-slate-400 hover:text-slate-600">
                            <Linkedin className="h-5 w-5" />
                            <span className="sr-only">LinkedIn</span>
                        </Link>
                        <Link href="#" className="text-slate-400 hover:text-slate-600">
                            <Facebook className="h-5 w-5" />
                            <span className="sr-only">Facebook</span>
                        </Link>
                    </div>
                </div>
            </div>
        </footer>
    )
}
