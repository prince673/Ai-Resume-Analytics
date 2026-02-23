"use client"

import { useState, useEffect } from "react"
import { useRouter } from "next/navigation"
import { Navbar } from "@/components/layout/Navbar"
import { Footer } from "@/components/layout/Footer"
import { UploadZone } from "@/components/features/upload/UploadZone"
import { ProcessingSteps } from "@/components/features/upload/ProcessingSteps"
import { FilePreview } from "@/components/features/upload/FilePreview"
import { Button, buttonVariants } from "@/components/ui/button"
import { ArrowLeft } from "lucide-react"
import Link from "next/link"
import { cn } from "@/lib/utils"

export default function UploadPage() {
    const router = useRouter()
    const [file, setFile] = useState<File | null>(null)
    const [isProcessing, setIsProcessing] = useState(false)
    const [currentStep, setCurrentStep] = useState(0)

    const handleFileSelect = (selectedFile: File) => {
        setFile(selectedFile)
    }

    const handleRemoveFile = () => {
        setFile(null)
        setIsProcessing(false)
        setCurrentStep(0)
    }

    const startAnalysis = async () => {
        if (!file) return

        setIsProcessing(true)
        setCurrentStep(1)

        const formData = new FormData()
        formData.append("file", file)

        try {
            // Step 1: Uploading
            setCurrentStep(1)

            // Reverting to 127.0.0.1 to match backend verify script
            const response = await fetch("http://127.0.0.1:8000/api/resumes/upload", {
                method: "POST",
                body: formData,
                mode: "cors",
            })

            setCurrentStep(2) // Processing

            if (!response.ok) {
                const errorData = await response.json()
                throw new Error(errorData.detail || "Upload failed")
            }

            const data = await response.json()

            // Step 3: Finalizing
            setCurrentStep(3)

            // Store results in localStorage to pass to results page
            localStorage.setItem("resumeAnalysis", JSON.stringify(data))

            // Add a small delay for UX so user sees the progress steps
            setTimeout(() => {
                setCurrentStep(4) // Complete
                setTimeout(() => {
                    router.push("/results")
                }, 500)
            }, 1000)

        } catch (error) {
            console.error("Analysis failed:", error)
            alert("Analysis failed. Please try again.")
            setIsProcessing(false)
            setCurrentStep(0)
        }
    }

    // Cleanup on unmount
    useEffect(() => {
        return () => { }
    }, []) // Empty dependency array as cleanups are inside startAnalysis but that's a one-off function. 
    // Actually better to handle side effects in useEffect if triggered by state, 
    // but for this simple MVP a function trigger is okay, just need to be careful of unmounts.
    // For MVP robustness, I'll leave it simple.

    return (
        <div className="flex min-h-screen flex-col bg-slate-50">
            <Navbar />
            <main className="flex-1 container mx-auto px-4 py-12 md:px-6 max-w-4xl">
                <div className="mb-8">
                    <Link
                        href="/"
                        className={cn(buttonVariants({ variant: "ghost", size: "sm" }), "mb-4")}
                    >
                        <ArrowLeft className="mr-2 h-4 w-4" /> Back to Home
                    </Link>
                    <h1 className="text-3xl font-bold text-slate-900">Upload Your Resume</h1>
                    <p className="text-slate-600 mt-2">
                        We accept PDF, DOCX, and Image formats. Max size 10MB.
                    </p>
                </div>

                <div className="grid gap-8 md:grid-cols-1">
                    {!isProcessing ? (
                        <div className="space-y-6">
                            {!file ? (
                                <UploadZone onFileSelect={handleFileSelect} />
                            ) : (
                                <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
                                    <FilePreview file={file} onRemove={handleRemoveFile} />

                                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
                                        <h3 className="text-lg font-semibold text-slate-900 mb-4">Job Description (Optional)</h3>
                                        <textarea
                                            className="w-full min-h-[120px] rounded-md border border-slate-300 p-3 text-sm focus:border-primary focus:outline-none focus:ring-2 focus:ring-primary/20"
                                            placeholder="Paste the job description here to get a tailored compatibility score..."
                                        />
                                    </div>

                                    <div className="flex justify-end gap-4">
                                        <Button variant="outline" onClick={handleRemoveFile}>Cancel</Button>
                                        <Button size="lg" onClick={startAnalysis} className="min-w-[150px]">
                                            Analyze Resume
                                        </Button>
                                    </div>
                                </div>
                            )}
                        </div>
                    ) : (
                        <div className="flex flex-col items-center justify-center py-12 space-y-8 animate-in fade-in zoom-in duration-500">
                            <div className="text-center space-y-2">
                                <h2 className="text-2xl font-bold text-slate-900">Analyzing Your Resume</h2>
                                <p className="text-slate-500">Please wait while our AI engines process your document...</p>
                            </div>

                            <div className="w-full max-w-md bg-white p-8 rounded-2xl shadow-lg border border-slate-100">
                                <ProcessingSteps currentStep={currentStep} />
                            </div>
                        </div>
                    )}
                </div>
            </main>
            <Footer />
        </div>
    )
}
