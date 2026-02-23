import {
    CheckCircle,
    Target,
    Zap,
    Layout,
    FileText,
    Shield
} from "lucide-react"

const features = [
    {
        icon: Target,
        title: "ATS Compatibility",
        description: "Check if your resume passes Applicant Tracking Systems used by 99% of Fortune 500 companies."
    },
    {
        icon: Zap,
        title: "Instant Scoring",
        description: "Get a detailed score (0-100) based on content, impact, and keyword relevance."
    },
    {
        icon: CheckCircle,
        title: "Skill Matching",
        description: "Compare your skills against job descriptions to find gaps and improvement areas."
    },
    {
        icon: FileText,
        title: "Grammar & Clarity",
        description: "AI-powered proofreading to eliminate typos and enhance sentence structure."
    },
    {
        icon: Layout,
        title: "Layout Optimization",
        description: "Ensure your resume layout is clean, professional, and parser-friendly."
    },
    {
        icon: Shield,
        title: "Privacy Focused",
        description: "Your data is processed securely and never shared with third parties."
    }
]

export function FeaturesSection() {
    return (
        <section id="features" className="bg-white py-24">
            <div className="container mx-auto px-4 md:px-6">
                <div className="text-center mb-16">
                    <h2 className="text-3xl font-bold tracking-tight text-slate-900 sm:text-4xl mb-4">
                        Everything you need to perfect your resume
                    </h2>
                    <p className="max-w-2xl mx-auto text-lg text-slate-600">
                        Our AI-driven platform analyzes every aspect of your resume to increase your interview chances.
                    </p>
                </div>

                <div className="grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3">
                    {features.map((feature, index) => (
                        <div
                            key={index}
                            className="group relative rounded-2xl border border-slate-200 bg-white p-8 hover:border-blue-100 hover:shadow-lg hover:shadow-blue-500/5 transition-all duration-300"
                        >
                            <div className="mb-4 inline-flex h-12 w-12 items-center justify-center rounded-lg bg-blue-50 text-blue-600 group-hover:bg-blue-600 group-hover:text-white transition-colors duration-300">
                                <feature.icon className="h-6 w-6" />
                            </div>
                            <h3 className="mb-2 text-xl font-bold text-slate-900">
                                {feature.title}
                            </h3>
                            <p className="text-slate-600">
                                {feature.description}
                            </p>
                        </div>
                    ))}
                </div>
            </div>
        </section>
    )
}
