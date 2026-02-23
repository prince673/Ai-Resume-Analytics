

const steps = [
    {
        number: "01",
        title: "Upload Resume",
        description: "Upload your existing resume in PDF, DOCX, or Image format."
    },
    {
        number: "02",
        title: "AI Analysis",
        description: "Our advanced AI parses content, structure, and extracts key skills."
    },
    {
        number: "03",
        title: "Get Results",
        description: "Receive an instant score, detailed feedback, and improvement tips."
    }
]

export function HowItWorksSection() {
    return (
        <section id="how-it-works" className="bg-slate-50 py-24">
            <div className="container mx-auto px-4 md:px-6">
                <div className="text-center mb-16">
                    <h2 className="text-3xl font-bold tracking-tight text-slate-900 sm:text-4xl mb-4">
                        How it works
                    </h2>
                    <p className="max-w-2xl mx-auto text-lg text-slate-600">
                        Simple 3-step process to transform your resume into a job-winning document.
                    </p>
                </div>

                <div className="relative grid grid-cols-1 gap-8 md:grid-cols-3">
                    {/* Connecting Line (Desktop) */}
                    <div className="absolute top-12 left-0 hidden w-full md:block">
                        <div className="h-1 w-full bg-gradient-to-r from-blue-100 via-blue-200 to-blue-100" />
                    </div>

                    {steps.map((step, index) => (
                        <div key={index} className="relative flex flex-col items-center text-center">
                            <div className="relative z-10 mb-6 flex h-24 w-24 items-center justify-center rounded-full border-4 border-white bg-blue-600 text-3xl font-bold text-white shadow-xl">
                                {step.number}
                            </div>
                            <h3 className="mb-3 text-xl font-bold text-slate-900">
                                {step.title}
                            </h3>
                            <p className="text-slate-600">
                                {step.description}
                            </p>
                        </div>
                    ))}
                </div>
            </div>
        </section>
    )
}
