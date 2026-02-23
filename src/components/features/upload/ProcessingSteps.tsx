import { motion } from "framer-motion"
import { CheckCircle2, Circle, Loader2 } from "lucide-react"
import { cn } from "@/lib/utils"

interface ProcessingStepsProps {
    currentStep: number // 1 to 4
}

const steps = [
    { id: 1, label: "Parsing Resume Content" },
    { id: 2, label: "Analyzing Layout & Structure" },
    { id: 3, label: "Extracting Skills & Entities" },
    { id: 4, label: "Generating Final Report" },
]

export function ProcessingSteps({ currentStep }: ProcessingStepsProps) {
    return (
        <div className="mx-auto max-w-md w-full space-y-4">
            {steps.map((step) => {
                const isCompleted = currentStep > step.id
                const isCurrent = currentStep === step.id


                return (
                    <motion.div
                        key={step.id}
                        initial={{ opacity: 0, x: -20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: step.id * 0.1 }}
                        className={cn(
                            "flex items-center gap-4 rounded-xl border p-4 transition-colors",
                            isCurrent ? "border-primary bg-blue-50/50" : "border-transparent bg-transparent",
                            isCompleted ? "text-success" : "text-slate-500"
                        )}
                    >
                        <div className="flex-shrink-0">
                            {isCompleted ? (
                                <CheckCircle2 className="h-6 w-6 text-success" />
                            ) : isCurrent ? (
                                <Loader2 className="h-6 w-6 animate-spin text-primary" />
                            ) : (
                                <Circle className="h-6 w-6 text-slate-200" />
                            )}
                        </div>
                        <p className={cn(
                            "font-medium",
                            isCurrent && "text-primary font-bold",
                            isCompleted && "text-slate-900"
                        )}>
                            {step.label}
                        </p>
                    </motion.div>
                )
            })}
        </div>
    )
}
