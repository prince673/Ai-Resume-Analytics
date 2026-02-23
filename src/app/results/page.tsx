"use client"

import { Navbar } from "@/components/layout/Navbar"
import { Footer } from "@/components/layout/Footer"
import { ProgressRing } from "@/components/features/results/ProgressRing"
import { Button, buttonVariants } from "@/components/ui/button"
import { useState, useEffect } from "react"
import { useRouter } from "next/navigation"
import {
    Download,
    RotateCcw,
    User,
    Mail,
    Phone,
    MapPin,
    CheckCircle2,
    AlertTriangle,
    XCircle
} from "lucide-react"
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import Link from "next/link"
import { cn } from "@/lib/utils"

interface AnalysisResult {
    profile: {
        name?: string
        email?: string
        phone?: string
        location?: string
    }
    scores: {
        ats_score: number
        skill_score: number
        layout_score: number
    }
    skills: string[]
    layout_analysis: string[]
    suggestions: string[]
    ats_report?: {
        grade: string
        strengths: string[]
        weaknesses: string[]
    }
    career_recommendations?: {
        recommended_roles: string[]
        skill_gaps: string[]
        learning_path?: {
            role: string
            project_idea: string
            certification: string
        }
    }
}

export default function ResultsPage() {
    const [results, setResults] = useState<AnalysisResult | null>(null)
    const router = useRouter()

    useEffect(() => {
        const storedData = localStorage.getItem("resumeAnalysis")
        if (!storedData) {
            router.push("/upload")
            return
        }
        try {
            const parsedData = JSON.parse(storedData)
            if (!results) {
                // eslint-disable-next-line
                setResults(parsedData)
            }
        } catch (e) {
            console.error("Failed to parse results", e)
            router.push("/upload")
        }
    }, [router, results])

    if (!results) {
        return <div className="min-h-screen flex items-center justify-center bg-slate-50">Loading...</div>
    }

    const { profile, scores, skills, layout_analysis, suggestions, ats_report, career_recommendations } = results

    // Determine color based on grade
    const getGradeColor = (grade: string) => {
        if (["A", "B"].includes(grade)) return "text-success"
        if (["C"].includes(grade)) return "text-warning"
        return "text-danger"
    }

    return (
        <div className="flex min-h-screen flex-col bg-slate-50">
            <Navbar />
            <main className="flex-1 container mx-auto px-4 py-8 md:px-6 mb-12">
                <div className="flex flex-col md:flex-row items-start md:items-center justify-between mb-8 gap-4">
                    <div>
                        <h1 className="text-3xl font-bold text-slate-900">Analysis Results</h1>
                        <p className="text-slate-600">Detailed report for {profile.name || "Candidate"}</p>
                    </div>
                    <div className="flex gap-3">
                        <Button variant="outline" size="sm" onClick={() => window.print()}>
                            <Download className="mr-2 h-4 w-4" /> Save PDF
                        </Button>
                    </div>
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                    {/* Left Column: Score & Profile */}
                    <div className="space-y-6">
                        {/* ATS Score Card */}
                        <Card className="overflow-hidden">
                            <CardHeader className="bg-slate-900 text-white text-center pb-8 pt-6">
                                <CardTitle>ATS Compatibility</CardTitle>
                                <CardDescription className="text-slate-400">Overall Resume Grade</CardDescription>
                            </CardHeader>
                            <CardContent className="flex flex-col items-center justify-center -mt-6 bg-white pt-6 pb-6 relative z-10 rounded-t-3xl border-t border-slate-100">
                                <div className="relative">
                                    <ProgressRing score={scores.ats_score} size={180} strokeWidth={12} label={getScoreLabel(scores.ats_score)} />
                                    <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
                                        <div className="mt-20"> {/* Offset for visual centering below score */}
                                            {ats_report && (
                                                <span className={cn("text-6xl font-black", getGradeColor(ats_report.grade))}>
                                                    {ats_report.grade}
                                                </span>
                                            )}
                                        </div>
                                    </div>
                                </div>

                                {ats_report && (
                                    <div className="mt-4 w-full">
                                        <div className="grid grid-cols-2 gap-2 text-center text-xs">
                                            <div className="p-2 bg-slate-50 rounded-lg">
                                                <span className="block font-bold text-slate-900">Skill Score</span>
                                                <span className="text-slate-600">{scores.skill_score.toFixed(0)}/100</span>
                                            </div>
                                            <div className="p-2 bg-slate-50 rounded-lg">
                                                <span className="block font-bold text-slate-900">Layout</span>
                                                <span className="text-slate-600">{scores.layout_score.toFixed(0)}/100</span>
                                            </div>
                                        </div>
                                    </div>
                                )}
                            </CardContent>
                        </Card>

                        {/* Profile Card */}
                        <Card>
                            <CardHeader>
                                <CardTitle>Candidate Profile</CardTitle>
                            </CardHeader>
                            <CardContent className="space-y-4">
                                <div className="flex items-center gap-3 text-sm">
                                    <User className="h-4 w-4 text-slate-400" />
                                    <span className="font-medium text-slate-900">{profile.name || "Not detected"}</span>
                                </div>
                                <div className="flex items-center gap-3 text-sm">
                                    <Mail className="h-4 w-4 text-slate-400" />
                                    <span className="text-slate-600">{profile.email || "Not detected"}</span>
                                </div>
                                <div className="flex items-center gap-3 text-sm">
                                    <Phone className="h-4 w-4 text-slate-400" />
                                    <span className="text-slate-600">{profile.phone || "Not detected"}</span>
                                </div>
                                <div className="flex items-center gap-3 text-sm">
                                    <MapPin className="h-4 w-4 text-slate-400" />
                                    <span className="text-slate-600">{profile.location || "Not detected"}</span>
                                </div>
                            </CardContent>
                        </Card>

                        {/* Report Highlights (Strengths/Weaknesses) */}
                        {ats_report && (
                            <Card>
                                <CardHeader>
                                    <CardTitle>Report Highlights</CardTitle>
                                </CardHeader>
                                <CardContent className="space-y-4">
                                    <div>
                                        <h4 className="text-xs font-bold text-success uppercase mb-2 flex items-center gap-2">
                                            <CheckCircle2 className="h-3 w-3" /> Strengths
                                        </h4>
                                        <ul className="text-sm space-y-1">
                                            {ats_report.strengths.map((s: string, i: number) => (
                                                <li key={i} className="text-slate-600 flex items-start gap-2">
                                                    <span className="block w-1 h-1 mt-1.5 rounded-full bg-success shrink-0" />
                                                    {s}
                                                </li>
                                            ))}
                                        </ul>
                                    </div>
                                    <div className="pt-2 border-t border-slate-100">
                                        <h4 className="text-xs font-bold text-danger uppercase mb-2 flex items-center gap-2">
                                            <XCircle className="h-3 w-3" /> Weaknesses
                                        </h4>
                                        <ul className="text-sm space-y-1">
                                            {ats_report.weaknesses.map((w: string, i: number) => (
                                                <li key={i} className="text-slate-600 flex items-start gap-2">
                                                    <span className="block w-1 h-1 mt-1.5 rounded-full bg-danger shrink-0" />
                                                    {w}
                                                </li>
                                            ))}
                                        </ul>
                                    </div>
                                </CardContent>
                            </Card>
                        )}

                        <Link
                            href="/upload"
                            className={cn(buttonVariants({ variant: "outline" }), "w-full")}
                        >
                            <RotateCcw className="mr-2 h-4 w-4" /> Analyze Another Resume
                        </Link>
                    </div>

                    {/* Middle Column: Skills & Layout */}
                    <div className="lg:col-span-2 space-y-6">

                        {/* Career Recommendations (New) */}
                        {career_recommendations && (
                            <Card className="bg-slate-900 text-white border-0">
                                <CardHeader>
                                    <CardTitle className="text-white">Career Path Analysis</CardTitle>
                                    <CardDescription className="text-slate-400">AI-Recommended Roles based on your skills</CardDescription>
                                </CardHeader>
                                <CardContent className="space-y-6">
                                    <div>
                                        <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-3">Top Matches</span>
                                        <div className="flex flex-wrap gap-2">
                                            {career_recommendations.recommended_roles.map((role: string, i: number) => (
                                                <Badge key={i} className="bg-blue-600 hover:bg-blue-700 border-0 text-white px-3 py-1">
                                                    {role}
                                                </Badge>
                                            ))}
                                        </div>
                                    </div>

                                    {career_recommendations.learning_path && (
                                        <div className="bg-slate-800/50 rounded-lg p-4 border border-slate-700">
                                            <h4 className="text-sm font-semibold mb-2 text-blue-400">
                                                Recommended Path: {career_recommendations.learning_path.role}
                                            </h4>

                                            {career_recommendations.skill_gaps.length > 0 && (
                                                <div className="mb-4">
                                                    <span className="text-xs text-slate-400 block mb-1">Missing Skills to Learn:</span>
                                                    <div className="flex flex-wrap gap-1.5">
                                                        {career_recommendations.skill_gaps.map((g: string, i: number) => (
                                                            <Badge key={i} variant="outline" className="border-slate-600 text-slate-300 text-[10px]">
                                                                {g}
                                                            </Badge>
                                                        ))}
                                                    </div>
                                                </div>
                                            )}

                                            <div className="text-sm text-slate-300 space-y-2">
                                                <p><span className="text-emerald-400">Project Idea:</span> {career_recommendations.learning_path.project_idea}</p>
                                                <p><span className="text-amber-400">Certification:</span> {career_recommendations.learning_path.certification}</p>
                                            </div>
                                        </div>
                                    )}
                                </CardContent>
                            </Card>
                        )}

                        {/* Extracted Skills */}
                        <Card>
                            <CardHeader>
                                <CardTitle>Extracted Skills</CardTitle>
                            </CardHeader>
                            <CardContent>
                                <div className="flex flex-wrap gap-2">
                                    {skills && skills.length > 0 ? (
                                        skills.map((skill: string, idx: number) => (
                                            <Badge key={idx} variant="secondary">{skill}</Badge>
                                        ))
                                    ) : (
                                        <p className="text-sm text-slate-500">No specific skills detected.</p>
                                    )}
                                </div>
                            </CardContent>
                        </Card>

                        {/* Layout & Formatting */}
                        <Card>
                            <CardHeader>
                                <CardTitle>Layout & Formatting Analysis</CardTitle>
                            </CardHeader>
                            <CardContent>
                                <div className="space-y-3">
                                    {layout_analysis && layout_analysis.length > 0 ? (
                                        layout_analysis.map((issue: string, idx: number) => (
                                            <div key={idx} className="flex items-start gap-3 p-3 rounded-lg border border-slate-100 bg-slate-50">
                                                <AlertTriangle className="h-5 w-5 text-warning shrink-0" />
                                                <div>
                                                    <p className="text-sm text-slate-700">{issue}</p>
                                                </div>
                                            </div>
                                        ))
                                    ) : (
                                        <div className="flex items-center gap-2 p-3 text-success bg-green-50 rounded-lg">
                                            <CheckCircle2 className="h-5 w-5" />
                                            <span className="text-sm font-medium">Layout looks good!</span>
                                        </div>
                                    )}
                                </div>
                            </CardContent>
                        </Card>

                        {/* Suggestions */}
                        <Card className="border-l-4 border-l-blue-600">
                            <CardHeader>
                                <CardTitle>AI Improvement Suggestions</CardTitle>
                                <CardDescription>Actionable tips to improve your grade</CardDescription>
                            </CardHeader>
                            <CardContent className="grid gap-4">
                                {suggestions && suggestions.length > 0 ? (
                                    suggestions.map((text: string, idx: number) => (
                                        <div key={idx} className="p-3 rounded-lg border border-slate-200 bg-white flex gap-3 items-start">
                                            <div className="flex-shrink-0 w-2 h-2 mt-2 rounded-full bg-blue-400" />
                                            <p className="text-sm text-slate-600">{text}</p>
                                        </div>
                                    ))
                                ) : (
                                    <p className="text-sm text-slate-500">No specific suggestions found.</p>
                                )}
                            </CardContent>
                        </Card>
                    </div>
                </div>
            </main>
            <Footer />
        </div>
    )
}

function getScoreLabel(score: number) {
    if (score >= 90) return "Excellent"
    if (score >= 75) return "Good"
    if (score >= 50) return "Fair"
    return "Needs Work"
}
